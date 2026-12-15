import numpy as np

from traitlets import Instance, Tuple, Dict, observe
from ipywidgets import widgets as wg
import k3d

from .k3dplot import MyPlot

dot2 = lambda v: (v * v).sum(axis=-1)


def pick_object(plot: MyPlot, event: dict):
    return plot.get(event["K3DIdentifier"])



def guess_datashape(obj: k3d.objects.Drawable):
    if obj.custom_data and '@' in obj.custom_data:
        return np.shape(obj.custom_data['@'])[:-1]
    if isinstance(obj, k3d.objects.Points):
        return obj.positions.shape[:-1]
    if isinstance(obj, k3d.objects.Texture):
        if len(obj.attribute):
            return obj.attribute.shape
    if isinstance(obj, k3d.objects.Surface):
        return obj.heights.shape
    if isinstance(obj, k3d.objects.Mesh):
        return obj.vertices.shape[:-1]        


def guess_datapick(obj: k3d.objects.Drawable, datashape: tuple, event):
    
    if isinstance(obj, k3d.objects.Points):
        return np.unravel_index(event['index'], datashape)
    
    if isinstance(obj, k3d.objects.Texture):
        yres, xres = datashape
        u = event["uv"]["x"]
        v = event["uv"]["y"]
        return (int(v * yres), int(u * xres))
        
    if isinstance(obj, k3d.objects.Surface):
        yres, xres = datashape
        xmin, xmax, ymin, ymax, zmin, zmax = obj.get_bounding_box()
        x, y, _ = event["position"]
        u = (x - xmin) / (xmax - xmin)
        v = (y - ymin) / (ymax - ymin)
        return (int(v * yres), int(u * xres))

    if isinstance(obj, k3d.objects.Mesh):
        return (np.argmin(dot2(obj.vertices - event['position'])),)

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
        obj = pick_object(self.plot, event)
        datashape = guess_datashape(obj)
        dataindex = guess_datapick(obj, datashape, event)

        self.clicked = pos
        self.picked = obj
        self.index = dataindex if dataindex is not None else () 

        custom_data = getattr(self.picked, 'custom_data', None)
        if dataindex and custom_data:
            idx = dataindex[0] if len(dataindex) == 1 else dataindex
            self.data = {k: vals[idx] for k, vals in custom_data.items()}
        else:
            self.data = {}