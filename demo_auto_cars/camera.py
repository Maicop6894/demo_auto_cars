from pyrr import Matrix44, Vector3
import numpy as np

class Camera:
    def __init__(self):
        self.view = Matrix44.identity()

    def get_view(self, vehicle):
        pos = Vector3([
            vehicle.x - 10*np.cos(vehicle.yaw),
            vehicle.y - 10*np.sin(vehicle.yaw),
            6
        ])
        target = Vector3([vehicle.x, vehicle.y, 0])

        # 🔥 LƯU view matrix
        self.view = Matrix44.look_at(
            pos, target, Vector3([0, 0, 1])
        )
        return self.view

    def get_projection(self, width, height):
        return Matrix44.perspective_projection(
            60, width / height, 0.1, 1000
        )

    def get_view_matrix(self):
        return self.view
