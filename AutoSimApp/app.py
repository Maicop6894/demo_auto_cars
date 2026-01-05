import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow,
    QSplitter
)
from PySide6.QtCore import Qt

from core.scene import Scene
from render.renderer import Renderer
from ui.inspector import Inspector
from ui.toolbar import ToolBar
from core.engine import Engine
from PySide6.QtCore import QTimer
from controllers.mpc_controller import MPCController


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Autonomous Vehicle Editor")
        self.resize(1400, 800)

        self.scene = Scene()

        self.renderer = Renderer(self.scene)
        self.inspector = Inspector(self.scene, self.renderer)

        self.scene.on_select = self.on_select_object

        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(self.renderer)
        splitter.addWidget(self.inspector)
        splitter.setSizes([1100, 300])

        self.setCentralWidget(splitter)
        self.addToolBar(ToolBar(self))
        self.engine = Engine(self.scene)
        self.timer = QTimer()
        self.timer.timeout.connect(self.tick)
        self.timer.start(16)

        self.mpc = MPCController()
        self.running = True

    def tick(self):
        if not self.running:
            return

        v = self.scene.get_vehicle()
        r = self.scene.get_road()
        if not v or not r:
            return

        if v.manual:
            control = (0, 0)
        else:
            control = self.mpc.control(v, r)

        v.update(control, 0.016)
        self.renderer.update()


    def on_select_object(self, obj):
        if obj:
            self.inspector.build_for_object(obj)
        else:
            self.inspector.build_empty()

    def keyPressEvent(self, event):
        v = self.scene.get_vehicle()
        if not v:
            return

        if event.key() == Qt.Key_Space:
            self.running = not self.running

        v.manual = event.key() in [Qt.Key_W, Qt.Key_A, Qt.Key_S, Qt.Key_D]

        if v.manual:
            if event.key() == Qt.Key_W:
                v.speed += 1
            if event.key() == Qt.Key_S:
                v.speed -= 1
            if event.key() == Qt.Key_A:
                v.yaw += 5
            if event.key() == Qt.Key_D:
                v.yaw -= 5



if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())
