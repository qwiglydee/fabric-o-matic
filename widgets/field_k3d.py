from typing import Any
import numpy as np
from numpy.typing import NDArray

import k3d
from k3d.helpers import map_colors
from k3d.objects import Drawable

from ipywidgets import widgets as wg
import traitlets as tr


from lab.gridspace import lattice_snap


def pprintnp(value: float | NDArray):
    if isinstance(value, float):
        return f"{value:.03f}"
    elif isinstance(value, np.ndarray):
        return "[" + (" ".join(f"{v:.03f}" for v in value)) + "]"
    else:
        return repr(value)


def sample_field(field: tuple, xyz: tuple[float, float, float]) -> tuple[NDArray, NDArray, NDArray]:
    """Sample 2d or 1d field"""
    assert field is not None
    lattice, values = field
    idx, crd = lattice_snap(lattice, np.array(xyz))
    return idx, tuple(crd), values[idx]


class K3DView(wg.VBox):
    """Mega combo widget to display data fields.
    The fields are defined by lattice and values associated with each layer.

    Lattices should be of (res×2) or (res×3).
    Values should be (res×any)

    Clicking on objects revieals closest data point and values.
    """

    bounds: tuple  # xmin xmax ymin ymax zmin zmax

    picklayer = tr.Unicode(allow_none=True, default_value=None)
    """Layer being picked"""

    picked = tr.Tuple(allow_none=True, default_value=None)
    """Coords of clicked point"""

    sampled = tr.Tuple(allow_none=True, default_value=None)
    """Index of closest point in lattice/values """

    snapped = tr.Tuple(allow_none=True, default_value=None)
    """Coords of the data point in lattice"""

    fields: dict[str, tuple[NDArray, NDArray]]
    plot: k3d.Plot
    idmap: dict
    layers: wg.SelectMultiple
    statusbar: wg.Label
    sampleview: wg.GridBox
    debug: wg.Output
    samples: dict

    def __init__(self, bounds: tuple[float, ...], k3plot: dict | None = None, **kwargs):
        self.bounds = bounds
        self.statusbar = wg.Label()
        self.layers = wg.SelectMultiple(options={}, rows=10)
        self.sampleview = wg.GridBox(layout=dict(grid_template_columns="repeat(4, auto)"))
        self.debug = wg.Output()

        xmin, xmax, ymin, ymax, zmin, zmax = bounds
        xmid, ymid = (xmin + xmax) / 2, (ymin + ymax) / 2

        k3kwargs: dict[str, Any] = dict(
            grid=(xmin, ymin, zmin, xmax, ymax, zmax),
            grid_auto_fit=False,
            menu_visibility=False,
            camera=(xmid, ymid, 2, xmid, ymid, 0, 0, 1, 0),
            camera_auto_fit=False,
            mode="callback",
        )
        if k3plot:
            k3kwargs.update(k3plot)

        self.plot = k3d.Plot(**k3kwargs)
        self.fields = {}
        self.samples = {}
        self.idmap = {}
        self.init_aims()
        self.auxstuff = self.plot.object_ids

        super().__init__([wg.HBox([self.plot, wg.VBox([self.layers, self.sampleview], layout=dict(width="400px", margin="8px"))]), self.statusbar], **kwargs)

        self.layers.observe(self.on_select, "value")

    xaim: k3d.objects.Line
    yaim: k3d.objects.Line
    zaim: k3d.objects.Line
    pick: k3d.objects.Points

    def init_aims(self):
        xmin, xmax, ymin, ymax = self.bounds[:-2]
        self.yaim = k3d.line(((xmin, 0, 0), (xmax, 0, 0)), width=0.005, color=0, opacity=0.5, visible=False)
        self.xaim = k3d.line(((0, ymin, 0), (0, ymax, 0)), width=0.005, color=0, opacity=0.5, visible=False)
        self.zaim = k3d.line(((0, 0, 0), (0, 0, 0)), width=0.005, color=0, opacity=0.5, visible=False)
        self.snap = k3d.points([(0, 0, 0)], point_size=0.1, color=0, opacity=0.125, visible=False)
        self.plot.object_ids = [self.xaim.id, self.yaim.id, self.zaim.id, self.snap.id]

    @tr.observe("picked")
    def update_picked(self, _):
        if self.picked is None:
            self.yaim.vertices = []
            self.xaim.vertices = []
            self.zaim.vertices = []
            self.xaim.visible = False
            self.yaim.visible = False
            self.zaim.visible = False
        else:
            x, y, z = self.picked
            xmin = max(self.bounds[1], x)
            xmax = min(self.bounds[0], x)
            ymin = max(self.bounds[3], y)
            ymax = min(self.bounds[2], y)
            zmin = max(self.bounds[5], z)
            zmax = min(self.bounds[4], z)
            self.yaim.vertices = [(xmin, y, 0), (xmax, y, 0)]
            self.xaim.vertices = [(x, ymin, 0), (x, ymax, 0)]
            self.zaim.vertices = [(x, y, zmin), (x, y, zmax)]
            self.xaim.visible = True
            self.yaim.visible = True
            self.zaim.visible = True

    @tr.observe("snapped")
    def update_snapped(self, _):
        if not self.snapped:
            self.snap.positions = []
            self.snap.visible = False
        else:
            snp = self.snapped
            if len(snp) == 3 and snp[2] != 0:
                self.snap.positions = [(snp[0], snp[1], 0), snp]
            else:
                self.snap.positions = [(snp[0], snp[1], 0)]
            self.snap.visible = True

    @tr.observe("picklayer", "picked", "sampled", "snapped")
    def update_status(self, _):
        status = ""
        if self.picked:
            status += " ".join(f"{c:+.04f}" for c in self.picked)
        if self.picklayer:
            status += f" | {self.picklayer}"
        if self.sampled:
            status += "[" + " ".join(f"{i:d}" for i in self.sampled) + "]"
        if self.snapped:
            status += " ⇒ " + " ".join(f"{c:+.04f}" for c in self.snapped)
        self.statusbar.value = status

    def add(self, name: str, obj: Drawable, lattice: NDArray = None, values: NDArray = None) -> Drawable:
        """Add a drawable with sampling support
        space: grid (any shape) of coords or params
        values: grid (same shape) of values either scalar or vector
        """
        if lattice is None or values is None:
            lattice = None
            values = None
        else:
            assert lattice.shape[:-1] == values.shape[:-1]
            self.fields[name] = (lattice, values)

        if name in self.layers.options:
            self.rem(name)

        obj.name = name
        self.idmap[obj.id] = obj
        self.plot.object_ids = self.auxstuff + list(self.idmap.keys())
        self.layers.options = {obj.name: obj for obj in self.idmap.values()}

        self.layers.value = (obj,)
        return obj

    def get(self, name: str) -> Drawable | None:
        return self.layers.options[name]

    def rem(self, name: str):
        obj = self.layers.options[name]
        del self.idmap[obj.id]
        self.plot.object_ids = self.auxstuff + list(self.idmap.keys())
        self.layers.options = {obj.name: obj for obj in self.idmap.values()}

    def texture(self, name, lattice: NDArray = None, values: NDArray = None, **kwargs) -> Drawable:
        """Texture, aligned to gridspace by pixel centers"""
        if values is None:
            values = kwargs.get("attribute", None)
        return self.add(name, k3d.texture(bounds=self.bounds[:-2], click_callback=self.on_click, **kwargs), lattice, values)

    def surface(self, name, lattice: NDArray = None, values: NDArray = None, **kwargs) -> Drawable:
        """Texture, aligned to gridspace by surface vertices"""
        if values is None:
            values = kwargs.get("attribute", None)

        # actual space bounds
        xx = lattice[..., 0]
        xmin, xmax = np.min(xx), np.max(xx)
        yy = lattice[..., 1]
        ymin, ymax = np.min(yy), np.max(yy)
        bounds = (xmin, xmax, ymin, ymax)

        return self.add(name, k3d.surface(bounds=bounds, click_callback=self.on_click, **kwargs), lattice, values)

    def points(self, name, lattice: NDArray = None, values: NDArray = None, **kwargs) -> Drawable:
        if lattice is None:
            lattice = kwargs["positions"]
        if values is None:
            values = kwargs.get("attribute", None)

        return self.add(name, k3d.points(click_callback=self.on_click, **kwargs), lattice, values)

    def vectors(self, name, lattice: NDArray = None, values: NDArray = None, **kwargs) -> Drawable:
        if lattice is None:
            lattice = kwargs["origins"]

        attributes = kwargs.pop("attribute", None)
        if attributes is not None and "color_map" in kwargs:
            assert attributes.shape[-1] == 1
            color_map = kwargs.pop("color_map", None)
            color_rng = kwargs.pop("color_range", None)
            colors = map_colors(attributes, color_map, color_range=color_rng).astype(np.uint32)
            colors = np.dstack((np.zeros_like(colors), colors))
            kwargs["colors"] = colors

        if values is None and attributes is not None:
            values = attributes

        return self.add(name, k3d.vectors(**kwargs), lattice, values)

    def line(self, name, lattice: NDArray = None, values: NDArray = None, **kwargs) -> Drawable:
        if lattice is None:
            lattice = kwargs["vertices"]
        if values is None:
            values = kwargs.get("attribute", None)

        kwargs["width"] = kwargs.pop("line_width")

        return self.add(name, k3d.line(**kwargs), lattice, values)

    def mesh(self, name, lattice: NDArray = None, values: NDArray = None, **kwargs) -> Drawable:
        if values is None:
            values = kwargs.get("attribute", None)

        return self.add(name, k3d.mesh(click_callback=self.on_click, **kwargs), lattice, values)

    def on_select(self, data):
        selected = self.layers.value
        for o in self.layers.options.values():
            o.visible = o in selected

        colored = [s.id for s in selected if hasattr(s, "color_map")]
        if len(colored) == 1:
            self.plot.colorbar_object_id = colored[0]
        else:
            self.plot.colorbar_object_id = -1

        self.snapped = None
        self.sampled = None
        # force resample the same pick
        if len(self.layers.value) == 1 and self.picked:
            self.picklayer = self.layers.value[0].name
        else:
            self.picklayer = None

    def on_click(self, data):
        xyz = data["position"]
        obj = self.idmap[data["K3DIdentifier"]]

        self.sampled = None
        self.snapped = None

        self.picked = xyz
        self.picklayer = obj.name  # should go after picked

    @tr.observe("picked")
    def sample_pick(self, _):
        if self.picked is None:
            self.samples = {}
            self.update_sampleview()
            return

        self.samples = {name: sample_field(field, self.picked) for name, field in self.fields.items()}
        self.update_sampleview()

    @tr.observe("picklayer", "picked")
    def sample_snap(self, _):
        if self.picklayer is None or self.picklayer not in self.samples:
            self.sampled = None
            self.snapped = None
            return

        idx, crd, _val = self.samples[self.picklayer]
        self.sampled = idx
        self.snapped = crd

    def update_sampleview(self):
        labels = []
        for name, sample in self.samples.items():
            if sample is None:
                continue

            idx, smp, val = sample
            labels.append(wg.Label("<" + " ".join(f"{c:.02f}" for c in smp) + ">"))
            labels.append(wg.Label(name, style=dict(font_weight="bold")))
            labels.append(wg.Label("[" + ",".join(f"{i:d}" for i in idx) + "]"))
            labels.append(wg.Label("=" + pprintnp(val)))
        self.sampleview.children = tuple(labels)
