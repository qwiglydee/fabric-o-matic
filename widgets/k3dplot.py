from collections.abc import Iterable, Iterator

from k3d import Plot as origPlot
from k3d.objects import Drawable


class PlotDictMixin:
    """Common-sense-friendly dictionary interface to the plot.

    plot[name] = drawable  # add or replace an object in the plot (and assign a name)
    assert name in plot    # check if a name is assigned to an object in the plot
    drawable = plot[name]  # get object by name
    del plot[name]         # delete from plot (keep it's name)

    for name in plot.names() # iterate keys
        ...

    for obj in plot:       # iterate objects
        ...
    """

    def has(self, obj: Drawable):
        return obj.id in self.object_ids

    def get(self, key: str | int):
        found = tuple(o for o in self.objects if o.name == key or o.id == key)
        if len(found) == 1:
            return found[0]
        if len(found) > 1:
            raise ValueError(key)

    def add(self, *objs):
        self.objects = self.objects + [o for o in objs if o not in self.objects]
        self.object_ids = [o.id for o in self.objects]

    def rem(self, *objs):
        self.objects = [o for o in self.objects if o not in objs]
        self.object_ids = [o.id for o in self.objects]

    def repl(self, oldobj, newobj):
        self.objects = [newobj if o is oldobj else o for o in self.objects]
        self.object_ids = [o.id for o in self.objects]

    def names(self) -> Iterable[str]:
        return (o.name for o in self.objects)

    def __contain__(self, name: str) -> bool:
        return any(o.name == name for o in self.objects)

    def __setitem__(self, name: str, obj: Drawable):
        obj.name = name

        if self.has(obj):
            return

        found = self.get(name)
        if found is not None:
            self.repl(found, obj)
        else:
            self.add(obj)

    def __getitem__(self, name: str) -> Drawable:
        found = self.get(name)
        if found is None:
            raise KeyError(name)
        return found

    def __delitem__(self, name: str):
        found = self.get(name)
        if found is None:
            raise KeyError(name)
        self.rem(found)

    def __iter__(self) -> Iterator[Drawable]:
        return iter(self.objects)


class MyPlot(PlotDictMixin, origPlot):
    pass
