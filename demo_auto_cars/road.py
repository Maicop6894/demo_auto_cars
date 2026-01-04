import numpy as np
from scipy.interpolate import splprep, splev

class Road:
    def __init__(self, width=6, slope=0.05):
        self.width = width
        self.slope = slope
        self.vertices, self.indices = self._generate_mesh()
        self.centerline = self._generate_centerline()

    def _generate_centerline(self):
        ctrl = np.array([
            [0, 0],
            [40, 20],
            [80, 60],
            [140, 100]
        ]).T

        tck, _ = splprep(ctrl, s=0)
        u = np.linspace(0, 1, 200)
        x, y = splev(u, tck)
        z = self.slope * np.linspace(0, 100, len(x))
        return np.vstack((x, y, z)).T

    def _generate_mesh(self):
        cl = self._generate_centerline()
        vertices = []
        indices = []

        for i in range(len(cl)):
            if i < len(cl) - 1:
                dir = cl[i+1][:2] - cl[i][:2]
            else:
                dir = cl[i][:2] - cl[i-1][:2]

            dir = dir / np.linalg.norm(dir)
            normal = np.array([-dir[1], dir[0]])

            left = cl[i][:3].copy()
            right = cl[i][:3].copy()

            left[:2] += normal * self.width / 2
            right[:2] -= normal * self.width / 2

            vertices.extend(left)
            vertices.extend(right)

            if i < len(cl) - 1:
                idx = i * 2
                indices.extend([
                    idx, idx+1, idx+2,
                    idx+1, idx+3, idx+2
                ])

        return np.array(vertices, dtype='f4'), np.array(indices, dtype='i4')
