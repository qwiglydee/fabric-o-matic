from traitlets import observe
from ipywidgets import widgets as wg

from widgets.k3dplot import MyPlot


class PlotLayers(wg.VBox):
    """Tracking and toggling objects in plot"""

    plot: MyPlot
    selector: wg.SelectMultiple
    opacity: wg.FloatSlider

    def __init__(self, plot: MyPlot, **kwargs):
        self.plot = plot
        self.selector = wg.SelectMultiple(description="Layers", options={}, value=(), layout=dict(flex="auto", flex_flow="column", align_items="stretch"))
        self.opacity = wg.FloatSlider(description="Opacty", value=0.5, min=0.0, max=1.0, step=0.1, disabled=True, continuous_update=False)

        super().__init__([self.selector, self.opacity], **kwargs)
        self.plot.observe(self._upd_objects, "object_ids")
        self.selector.observe(self._upd_visibility, "value")
        self.opacity.observe(self._upd_opacity, "value")
        self._upd_objects(None)

    def update(self):
        self._upd_objects(None)

    def only(self):
        if len(self.selector.value) == 1:
            return self.plot.get(self.selector.value[0])

    def _upd_objects(self, _):
        self._initializing_traits_ = True
        objects = [o for o in self.plot.objects if o.name and o.name[0] != "#"]
        self.selector.options = {o.name: o.id for o in objects}
        self.selector.value = [o.id for o in objects if o.visible]
        self._initializing_traits_ = False

    def _upd_visibility(self, event):
        if self._initializing_traits_:
            return

        for obj in self.plot:
            if obj.name[0] == "#":
                continue
            obj.visible = obj.id in self.selector.value

        only = self.only()

        if only and hasattr(only, "opacity"):
            self.opacity.disabled = False
            self.opacity.value = only.opacity
        else:
            self.opacity.disabled = True

        if only and hasattr(only, "color_map"):
            self.plot.colorbar_object_id = only.id
        else:
            self.plot.colorbar_object_id = -1

    def _upd_opacity(self, event):
        if self._initializing_traits_:
            return

        only = self.only()

        if only and hasattr(only, "opacity"):
            only.opacity = self.opacity.value
