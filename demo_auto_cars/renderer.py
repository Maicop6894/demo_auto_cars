import pygame

SCALE = 4

class Renderer:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((900, 600))
        pygame.display.set_caption("Autonomous Car Demo")
        self.clock = pygame.time.Clock()

    def draw(self, road, vehicle):
        self.screen.fill((30, 30, 30))

        # Draw road
        for p in road.centerline:
            pygame.draw.circle(
                self.screen,
                (100, 100, 100),
                (int(p[0]*SCALE+100), int(p[1]*SCALE+100)),
                2
            )

        # Draw vehicle
        x = int(vehicle.x * SCALE + 100)
        y = int(vehicle.y * SCALE + 100)
        pygame.draw.circle(self.screen, (255, 0, 0), (x, y), 6)

        pygame.display.flip()
        self.clock.tick(60)
