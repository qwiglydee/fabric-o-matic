import numpy as np
from numpy.typing import ArrayLike

from traitlets import observe, Tuple, Unicode, Dict
from ipywidgets import widgets as wg
import k3d

from widgets.k3dplot import MyPlot
from lab.gridspace import Bounds


def pprintnpval(val):
    if isinstance(val, np.ndarray):
        return np.array_str(val, precision=3, suppress_small=True, max_line_width=None)
    elif isinstance(val, float):
        return f"{val:.3f}"
    else:
        return str(val)


class PlotPick(wg.Box):
    """Picking clicked objects, showing aims and custom_data

    Usage: k3d.something(..., click_callback=plotpick.click_handler)
    """

    plot: MyPlot

    picked = Tuple(allow_none=True)
    layer = Unicode(allow_none=True)
    sampled = Dict(allow_none=True)

    def __init__(self, plot: MyPlot, **kwargs):
        self.plot = plot
        self.init_aims()

        self.debug = wg.Output()

        super().__init__(
            [
                wg.HTML("..."),
                wg.HTML(""),
                wg.HTML(""),
            ],
            **kwargs,
        )

    def reset(self):
        self.picked = None
        self.layer = None
        self.sampled = None

    @observe("picked")
    def upd_picked(self, _):
        html = self.children[0]

        if self.picked is None:
            html.value = "&lt;...&gt;"
            return

        x, y, z = self.picked
        html.value = f"&lt;{x:.03f} {y:.03f} {z:.03f}&gt;"

    @observe("layer", "sampled")
    def upd_snapped(self, _):
        html = self.children[1]

        if self.layer is None:
            html.value = ""
            return

        status = f"<b>{self.layer}</b>"

        if self.sampled is not None and "@" in self.sampled:
            # integers
            status += "[" + " ".join(f"{c}" for c in self.sampled["@"]) + "]"

        html.value = status

    @observe("sampled")
    def upd_sampled(self, _):
        html = self.children[2]

        if self.sampled is None:
            html.value = ""
            return

        html.value = " = " + " | ".join(f"<b>{k}:</b> " + pprintnpval(v) for k, v in self.sampled.items() if k != "@")

    def init_aims(self):
        self.yaim = k3d.line([], width=0.005, color=0, opacity=0.5, visible=False, name="#aimx")
        self.xaim = k3d.line([], width=0.005, color=0, opacity=0.5, visible=False, name="#aimy")
        self.zaim = k3d.line([], width=0.005, color=0, opacity=0.5, visible=False, name="#aimz")
        self.spot = k3d.points([], point_size=0.025, color=0, opacity=0.25, visible=False, name="#spot")
        self.plot.add(self.xaim, self.yaim, self.zaim, self.spot)

    @observe("picked")
    def _upd_aims(self, _):
        if self.picked is None:
            self.yaim.vertices = ()
            self.xaim.vertices = ()
            self.zaim.vertices = ()
            self.xaim.visible = False
            self.yaim.visible = False
            self.zaim.visible = False
            return
        xmin, ymin, _zmin, xmax, ymax, _zmax = self.plot.grid
        x, y, z = self.picked
        self.yaim.vertices = [(xmin, y, 0), (xmax, y, 0)]
        self.xaim.vertices = [(x, ymin, 0), (x, ymax, 0)]
        self.zaim.vertices = [(x, y, 0), (x, y, z)]
        self.xaim.visible = True
        self.yaim.visible = True
        self.zaim.visible = True

    @observe("picked", "sampled")
    def _upd_spot(self, _):
        if self.picked is None:
            self.spot.positions = ()
            self.spot.visible = False
            return

        x, y, z = self.picked
        if self.sampled and "space" in self.sampled and np.shape(self.sampled["space"]) == (2,):
            x, y = self.sampled["space"]
        self.spot.positions = [(x, y, 0)] if np.isclose(z, 0) else [(x, y, 0), (x, y, z)]
        self.spot.visible = True

    def click_handler(self, event):
        pos = event["position"]
        oid = event["K3DIdentifier"]
        obj = self.plot.get(oid)

        # with self.debug:
        #     pprint(event)

        if obj is None:
            self.sampled = None
            self.layer = None
            return

        self.picked = pos
        self.layer = obj.name
        if isinstance(obj, k3d.objects.Points):
            ij = self.grid_point(obj, event)
        elif isinstance(obj, k3d.objects.Texture):
            ij = self.grid_texture(obj, event)
        elif isinstance(obj, k3d.objects.Surface):
            ij = self.grid_surface(obj, event)
        else:
            ij = None

        # with self.debug:
        #     print(f"{ij=}")

        if ij is not None:
            data = {"@": ij}
            if obj.custom_data is not None:
                data.update({k: vals[ij] for k, vals in obj.custom_data.items()})
            self.sampled = data
        else:
            self.sampled = None

    def grid_point(self, points: k3d.objects.Points, event: dict):
        grid = points.positions
        gshape = 1 if len(grid.shape) == 1 else grid.shape[:-1]
        idx = event["index"]
        return idx if gshape == 1 else np.unravel_index(idx, gshape)

    def grid_texture(self, texture: k3d.objects.Texture, event: dict):
        yres, xres = texture.attribute.shape[:2]
        u = event["uv"]["x"]
        v = event["uv"]["y"]
        return (int(v * yres), int(u * xres))

    def grid_surface(self, surface: k3d.objects.Surface, event: dict):
        yres, xres = surface.attribute.shape[:2]
        bounds = Bounds(*surface.get_bounding_box()).marged(xres, yres)
        xrng, yrng, _ = bounds.ranges
        x, y, _ = event["position"]
        u = (x - bounds.xmin) / xrng
        v = (y - bounds.ymin) / yrng
        return (int(v * yres), int(u * xres))
