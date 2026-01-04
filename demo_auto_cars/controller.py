import numpy as np

class PurePursuit:
    def __init__(self, lookahead=8):
        self.lookahead = lookahead

    def control(self, vehicle, road):
        dists = np.linalg.norm(
            road.centerline[:, :2] - vehicle.pos()[:2], axis=1
        )
        idx = dists.argmin()
        target = road.centerline[min(idx + self.lookahead, len(road.centerline)-1)]

        dx = target[0] - vehicle.x
        dy = target[1] - vehicle.y

        alpha = np.arctan2(dy, dx) - vehicle.yaw
        return np.clip(
            np.arctan2(2 * vehicle.L * np.sin(alpha), self.lookahead),
            -0.5, 0.5
        )
