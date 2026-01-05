import numpy as np
from models.base import SceneObject


class Road(SceneObject):
    def __init__(self):
        super().__init__()
        self.length = 30.0
        self.width = 4.0
        self.curvature = 2.0
        self.slope = 0.05
        self.resolution = 100

    def centerline(self):
        s = np.linspace(0, self.length, self.resolution)
        x = s
        y = self.curvature * np.sin(s * 0.3)
        z = self.slope * s
        return np.vstack((x, y, z)).T

    def boundaries(self):
        c = self.centerline()
        left = []
        right = []

        for i in range(len(c) - 1):
            p = c[i]
            d = c[i + 1] - p
            n = np.array([-d[1], d[0], 0])
            n /= np.linalg.norm(n) + 1e-6

            left.append(p + n * self.width / 2)
            right.append(p - n * self.width / 2)

        return np.array(left), np.array(right)
