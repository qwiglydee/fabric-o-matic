import numpy as np

from traitlets import Instance, Tuple, Dict, observe
from ipywidgets import widgets as wg
import k3d

from .k3dplot import MyPlot

def pprintval(val):
    if isinstance(val, np.ndarray):
        return np.array_str(val, precision=3, suppress_small=True, max_line_width=None)
    elif isinstance(val, float):
        return f"{val:.3f}"
    else:
        return str(val)



class DataPicker(wg.Box):
    plot: MyPlot
    
    clicked = Tuple()
    picked = Instance(k3d.objects.Drawable, allow_none=True)
    index = Tuple()
    data = Dict(allow_none=True)
    
    wg_coords: wg.HTML
    wg_layer: wg.HTML
    wg_data: wg.HTML
    
    def __init__(self, plot: MyPlot, **kwargs):
        self.wg_coords = wg.HTML()
        self.wg_layer = wg.HTML() 
        self.wg_data = wg.HTML()
        super().__init__([self.wg_coords, self.wg_layer, self.wg_data], **kwargs)
        self.plot = plot
        self._init_rulers()
        
    def reset(self):
        self.clicked = ()
        self.picked = None
        self.data = None
    
    def _init_rulers(self):
        self.yaim = k3d.line([], width=0.005, color=0, opacity=0.5, visible=False, name="#pickx", color_map=[])
        self.xaim = k3d.line([], width=0.005, color=0, opacity=0.5, visible=False, name="#picky", color_map=[])
        self.zaim = k3d.line([], width=0.005, color=0, opacity=0.5, visible=False, name="#pickz", color_map=[])
        self.spot = k3d.points([], point_size=0.025, color=0, opacity=0.25, visible=False, name="#pickspot", color_map=[])
        self.plot.add(self.xaim, self.yaim, self.zaim, self.spot)

    @observe('clicked')
    def _upd_rulers(self, _):
        if not self.clicked:
            self.yaim.vertices = ()
            self.xaim.vertices = ()
            self.zaim.vertices = ()
            self.xaim.visible = False
            self.yaim.visible = False
            self.zaim.visible = False
            self.wg_coords.value = ""
            return
        xmin, ymin, _zmin, xmax, ymax, _zmax = self.plot.grid
        x, y, z = self.clicked
        self.yaim.vertices = [(xmin, y, 0), (xmax, y, 0)]
        self.xaim.vertices = [(x, ymin, 0), (x, ymax, 0)]
        self.zaim.vertices = [(x, y, 0), (x, y, z)]
        self.xaim.visible = True
        self.yaim.visible = True
        self.zaim.visible = True
        self.wg_coords.value = ""

    @observe('clicked')
    def _upd_status_coords(self, _):
        if not self.clicked:
            self.wg_coords.value = ""
            return
        self.wg_coords.value = " ".join(f"{c:.03f}" for c in self.clicked)

    @observe('picked', 'index')
    def _upd_status(self, _):
        if self.picked is None:
            self.wg_layer.value = ""
            return
            
        status = [f"<b>{self.picked.name}</b>"]

        if self.index:
            status.append("[" + " ".join(f"{c}" for c in self.index) + "]")
            
        self.wg_layer.value = "".join(status)

    @observe('data')
    def _upd_status_data(self, _):
        if not self.index or self.picked is None:
            self.wg_data.value = ""
            return
        content = [ f"<span><b>{k}:</b> {pprintval(v)}</snap>"  for k, v in self.data.items() ]    
        self.wg_data.value = " ".join(content)
    
    def click_handler(self, event):
        pos = event["position"]
        oid = event["K3DIdentifier"]
        obj = self.plot.get(oid)

        if isinstance(obj, k3d.objects.Points):
            idx = self._snap_point(obj, event)
        elif isinstance(obj, k3d.objects.Texture):
            idx = self._snap_texture(obj, event)
        elif isinstance(obj, k3d.objects.Surface):
            idx = self._snap_surface(obj, event)
        else:
            idx = ()
        
        self.clicked = pos
        self.picked = obj
        self.index = idx
        self._grab_data()
    
    def _snap_point(self, points: k3d.objects.Points, event: dict):
        grid = points.positions
        gshape = 1 if len(grid.shape) == 1 else grid.shape[:-1]
        idx = event["index"]
        return idx if gshape == 1 else np.unravel_index(idx, gshape)

    def _snap_texture(self, texture: k3d.objects.Texture, event: dict):
        yres, xres = texture.attribute.shape[:2]
        u = event["uv"]["x"]
        v = event["uv"]["y"]
        return (int(v * yres), int(u * xres))

    def _snap_surface(self, surface: k3d.objects.Surface, event: dict):
        yres, xres = surface.attribute.shape[:2]
        xmin, xmax, ymin, ymax, zmin, zmax = surface.get_bounding_box()
        xrng = xmax - xmin
        yrng = ymax - ymin
        x, y, _ = event["position"]
        u = (x - xmin) / xrng
        v = (y - ymin) / yrng
        return (int(v * yres), int(u * xres))

    def _grab_data(self):
        custom_data = getattr(self.picked, 'custom_data')
        if not self.index or not custom_data:
            self.data = {}
            return
        idx = self.index
        
        self.data = {k: vals[idx] for k, vals in custom_data.items()}

        