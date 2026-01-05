from PySide6.QtWidgets import QMainWindow, QSplitter
from ui.toolbar import ToolBar
from ui.hierarchy import Hierarchy
from ui.inspector import Inspector
from core.scene import Scene
from core.engine import Engine
from render.renderer import Renderer

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AutoSim Editor")
        self.resize(1400, 900)

        self.scene = Scene()
        self.renderer = Renderer(self.scene)
        self.engine = Engine(self.scene, self.renderer)

        self.toolbar = ToolBar(self)
        self.addToolBar(self.toolbar)

        self.hierarchy = Hierarchy(self.scene)
        self.inspector = Inspector()

        splitter = QSplitter()
        splitter.addWidget(self.hierarchy)
        splitter.addWidget(self.renderer)
        splitter.addWidget(self.inspector)

        self.setCentralWidget(splitter)

        self.engine.start()
