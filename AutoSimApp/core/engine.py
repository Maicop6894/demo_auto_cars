import time


class Engine:
    def __init__(self, scene):
        self.scene = scene
        self.last_time = time.time()

    def update(self):
        now = time.time()
        dt = now - self.last_time
        self.last_time = now

        road = None
        for obj in self.scene.objects:
            if obj.__class__.__name__ == "Road":
                road = obj

        if not road:
            return

        for obj in self.scene.objects:
            if hasattr(obj, "update"):
                obj.update(road, dt)
