from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel,
    QDoubleSpinBox, QFormLayout
)
from PySide6.QtCore import Qt


class Inspector(QWidget):
    def __init__(self, scene, renderer):
        super().__init__()
        self.scene = scene
        self.renderer = renderer

        self.layout = QVBoxLayout(self)
        self.title = QLabel("Inspector")
        self.title.setAlignment(Qt.AlignCenter)

        self.form = QFormLayout()
        self.layout.addWidget(self.title)
        self.layout.addLayout(self.form)

        self.inputs = {}
        self.build_empty()

    def build_empty(self):
        self.clear()
        self.title.setText("Inspector")
        self.layout.addWidget(QLabel("No object selected"))

    def add_param(self, label, obj, attr, minv, maxv):
        spin = QDoubleSpinBox()
        spin.setRange(minv, maxv)
        spin.setDecimals(2)
        spin.setValue(getattr(obj, attr))
        spin.valueChanged.connect(
            lambda v: self.update_attr(obj, attr, v)
        )
        self.form.addRow(label, spin)

    def update_attr(self, obj, attr, value):
        setattr(obj, attr, value)
        self.renderer.update()

    def build_for_object(self, obj):
        self.clear()
        self.title.setText(obj.__class__.__name__)

        if hasattr(obj, "length"):
            self.add_param("Length", obj, "length", 1, 100)
            self.add_param("Width", obj, "width", 1, 20)
            self.add_param("Curvature", obj, "curvature", -10, 10)
            self.add_param("Slope", obj, "slope", -1, 1)
        else:
            for i, axis in enumerate(["X", "Y", "Z"]):
                spin = QDoubleSpinBox()
                spin.setRange(-1000, 1000)
                spin.setValue(obj.position[i])
                spin.valueChanged.connect(
                    lambda v, idx=i: self.update_position(idx, v)
                )
                self.form.addRow(f"Position {axis}", spin)

    def update_position(self, idx, value):
        if self.scene.selected:
            self.scene.selected.position[idx] = value
            self.renderer.update()

    def clear(self):
        while self.form.count():
            self.form.removeRow(0)
        for i in reversed(range(self.layout.count())):
            w = self.layout.itemAt(i).widget()
            if w and w != self.title:
                w.setParent(None)
