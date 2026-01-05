class GameObject:
    def __init__(self, name):
        self.name = name
        self.enabled = True
        self.position = [0.0, 0.0, 0.0]
        self.rotation = [0.0, 0.0, 0.0]

    def update(self, dt):
        pass

    def draw(self, renderer):
        pass
