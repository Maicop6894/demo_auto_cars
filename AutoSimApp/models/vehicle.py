import numpy as np
from models.base import SceneObject

class Vehicle(SceneObject):
    def __init__(self):
        super().__init__()
        self.position = [0, 0, 0]
        self.yaw = 0.0
        self.speed = 0.0
        self.target_speed = 8.0

        self.wheel_angle = 0.0
        self.manual = False

    def update(self, control, dt):
        accel, steer = control

        self.speed += accel * dt
        self.speed = max(0, min(self.speed, 20))

        self.yaw += steer * dt
        yaw_rad = np.radians(self.yaw)

        self.position[0] += self.speed * np.cos(yaw_rad) * dt
        self.position[1] += self.speed * np.sin(yaw_rad) * dt

        self.wheel_angle += self.speed * dt * 120
