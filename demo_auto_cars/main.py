import pygame
import moderngl
import numpy as np

from road import Road
from vehicle import Vehicle
from controller import PurePursuit
from camera import Camera
from vehicle_model import VehicleModel

# =========================
# INIT PYGAME + OPENGL
# =========================
pygame.init()
WIDTH, HEIGHT = 1000, 700
pygame.display.set_mode(
    (WIDTH, HEIGHT),
    pygame.OPENGL | pygame.DOUBLEBUF
)
pygame.display.set_caption("3D Autonomous Car Simulator")

ctx = moderngl.create_context()
ctx.enable(moderngl.DEPTH_TEST)

# =========================
# LOAD SHADERS
# =========================
with open("shaders/vertex.glsl") as f:
    vertex_shader = f.read()

with open("shaders/fragment.glsl") as f:
    fragment_shader = f.read()

prog = ctx.program(
    vertex_shader=vertex_shader,
    fragment_shader=fragment_shader,
)

# =========================
# CREATE WORLD OBJECTS
# =========================
road = Road()
vehicle = Vehicle()
controller = PurePursuit()
camera = Camera()

# 👉 XE 3D (THÊM)
vehicle_model = VehicleModel(ctx, prog)

# =========================
# ROAD MESH (VAO)
# =========================
road_vbo = ctx.buffer(road.vertices)
road_ibo = ctx.buffer(road.indices)

road_vao = ctx.vertex_array(
    prog,
    [(road_vbo, "3f", "in_position")],
    road_ibo
)

# =========================
# GAME LOOP
# =========================
clock = pygame.time.Clock()
running = True


while running:
    dt = clock.tick(60) / 1000.0
                                                  
    # -------- Events --------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # -------- UPDATE LOGIC --------
    keys = pygame.key.get_pressed()

    throttle = 0.0
    steer = 0.0
    manual_mode = False

    if keys[pygame.K_w]:
      throttle = 6.0
      manual_mode = True
    if keys[pygame.K_s]:
      throttle = -6.0
      manual_mode = True 
    if keys[pygame.K_a]:
       steer = 0.5
       manual_mode = True
    if keys[pygame.K_d]:
       steer = -0.5
       manual_mode = True
    if not manual_mode:
        steer = controller.control(vehicle, road)
        throttle = 2.0   # cruise speed
    vehicle.update(throttle,steer, dt)

    # -------- CLEAR SCREEN --------
    ctx.clear(0.1, 0.1, 0.15)

    # -------- CAMERA MATRICES --------
    view = camera.get_view(vehicle)
    proj = camera.get_projection(WIDTH, HEIGHT)

    # -------- DRAW ROAD --------
    MVP_road = proj * view
    prog["MVP"].write(MVP_road.astype("f4").tobytes())
    prog["color"].value = (0.4, 0.4, 0.4)  # xám
    road_vao.render()

    # -------- DRAW VEHICLE (3D + BÁNH QUAY) --------
    vehicle_model.draw(vehicle, camera, WIDTH, HEIGHT, dt)

    # -------- SWAP BUFFER --------
    pygame.display.flip()

# =========================
# CLEANUP
# =========================
pygame.quit()
