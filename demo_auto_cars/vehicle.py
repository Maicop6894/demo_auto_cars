import numpy as np

class Vehicle:
    def __init__(self):
        self.x = 0
        self.y = -3
        self.z = 0
        self.yaw = 0
#         self.v = 8
        self.L = 2.7
        self.v = 0.0
        self.max_v = 15.0
        self.acc = 0.0
        self.steer = 0.0

    def pos(self):
        return np.array([self.x, self.y, self.z])

    def update(self, throttle, steer, dt):
        self.steer = steer

        self.v += throttle * dt
        self.v = max(-5, min(self.v, self.max_v))

        self.x += self.v * np.cos(self.yaw) * dt
        self.y += self.v * np.sin(self.yaw) * dt
        self.yaw += self.v / self.L * np.tan(steer) * dt
