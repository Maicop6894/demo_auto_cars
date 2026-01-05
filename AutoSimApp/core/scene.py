class Scene:
    def __init__(self):
        self.objects = []
        self.selected = None
        self.on_select = None

    def add(self, obj):
        self.objects.append(obj)

    def select(self, obj):
        self.selected = obj
        if self.on_select:
            self.on_select(obj)
    def get_road(self):
        for obj in self.objects:
            if obj.__class__.__name__ == "Road":
                return obj
        return None

    def get_vehicle(self):
        for obj in self.objects:
            if obj.__class__.__name__ == "Vehicle":
                return obj
        return None
