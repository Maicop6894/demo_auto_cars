import numpy as np

class MPCController:
    def __init__(self):
        self.k_yaw = 1.5
        self.k_cte = 0.8
        self.k_speed = 1.0

    def control(self, vehicle, road):
        ref = road.centerline()

        pos = np.array(vehicle.position)
        dists = np.linalg.norm(ref[:, :2] - pos[:2], axis=1)
        idx = np.argmin(dists)

        target = ref[min(idx + 5, len(ref) - 1)]
        direction = target - pos

        desired_yaw = np.degrees(np.arctan2(direction[1], direction[0]))
        yaw_error = desired_yaw - vehicle.yaw
        yaw_error = (yaw_error + 180) % 360 - 180

        steer = self.k_yaw * yaw_error
        accel = self.k_speed * (vehicle.target_speed - vehicle.speed)

        return accel, steer

    def predict_path(self, vehicle, road, N=20, dt=0.1):
        x = np.array(vehicle.position)
        yaw = np.radians(vehicle.yaw)
        v = vehicle.speed

        path = []

        for _ in range(N):
            x[0] += v * np.cos(yaw) * dt
            x[1] += v * np.sin(yaw) * dt
            path.append(x.copy())

        return np.array(path)
