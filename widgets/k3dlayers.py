from traitlets import observe
from ipywidgets import widgets as wg

from widgets.k3dplot import MyPlot


class SelectLayers(wg.SelectMultiple):
    """Tracking and toggling objects in plot"""
    plot: MyPlot

    def __init__(self, plot: MyPlot, **kwargs):
        self.plot = plot
        if 'description' not in kwargs:
            kwargs['description'] = "Layers"
        super().__init__(**kwargs)
        self.plot.observe(lambda _: self._upd_props(), "object_ids")
        self._upd_props()

    def _upd_props(self):
        self._initializing_traits_ = True
        objects = [o for o in self.plot.objects if o.name and o.name[0] != "#"]
        self.options = {o.name: o.id for o in objects}
        self.value = [o.id for o in objects if o.visible]
        self._initializing_traits_ = False

    @observe('value')
    def _set_visibility(self, event):
        if self._initializing_traits_:
            return

        for obj in self.plot:
            if obj.name[0] == "#":
                continue
            obj.visible = obj.id in self.value

        if len(self.value) == 1:
             self.plot.colorbar_object_id = self.value[0]