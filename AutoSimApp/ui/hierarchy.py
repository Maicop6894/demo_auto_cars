from PySide6.QtWidgets import QListWidget

class Hierarchy(QListWidget):
    def __init__(self, scene):
        super().__init__()
        self.scene = scene
        self.refresh()

    def refresh(self):
        self.clear()
        for o in self.scene.objects:
            self.addItem(o.name)
