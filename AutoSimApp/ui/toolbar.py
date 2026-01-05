from PySide6.QtWidgets import QToolBar
from PySide6.QtGui import QAction

from models.vehicle import Vehicle
from models.road import Road


class ToolBar(QToolBar):
    def __init__(self, main):
        super().__init__("Tools")

        add_vehicle = QAction("➕ Vehicle", self)
        add_vehicle.triggered.connect(
            lambda: main.scene.add(Vehicle())
        )

        add_road = QAction("➕ Road", self)
        add_road.triggered.connect(
            lambda: main.scene.add(Road())
        )

        self.addAction(add_vehicle)
        self.addAction(add_road)
