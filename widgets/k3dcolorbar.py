from traitlets import observe
from ipywidgets import widgets as wg

from widgets.k3dplot import MyPlot


class SelectColorbar(wg.Select):
    """Switching colorbars"""

    plot: MyPlot
    selector: wg.Select

    def __init__(self, plot: MyPlot, **kwargs):
        self.plot = plot
        if 'description' not in kwargs:
            kwargs['description'] = "Colorbar"
        super().__init__(**kwargs)
        self.plot.observe(lambda _: self._upd_options(), "object_ids")
        self.plot.observe(lambda _: self._upd_value(), "colorbar_object_id")
        self._upd_options()
        self._upd_value()

    def _upd_options(self):
        self._initializing_traits_ = True
        objects = [o for o in self.plot.objects if o.name and hasattr(o, 'color_map') and o.color_map is not None and len(o.color_map) != 0]
        self.options = {o.name: o.id for o in objects }
        self._initializing_traits_ = False            
    
    def _upd_value(self):
        self._initializing_traits_ = True
        preselected = self.plot.colorbar_object_id
        if preselected != -1 and preselected in self.options.values():
            self.value = self.plot.colorbar_object_id
        else:
            self.value = None
        self._initializing_traits_ = False            

    @observe('value')
    def _set_colorbar(self, event):
        if self._initializing_traits_:
            return
        self.plot.colorbar_object_id = self.value
    