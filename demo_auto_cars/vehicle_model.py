import numpy as np
from pyrr import Matrix44
import math

class VehicleModel:
    def __init__(self, ctx, program):
        self.ctx = ctx
        self.program = program

        self.wheel_radius = 0.35
        self.wheel_base = 2.7
        self.track = 1.6

        self.wheel_rotation = 0.0

        self.body_vao = self._create_box(4.2, 1.9, 1.2)
        self.wheel_vao = self._create_cylinder(self.wheel_radius, 0.25)

    # ------------------ Mesh ------------------

    def _create_box(self, l, w, h):
        v = [
            -l/2,-w/2,0,   l/2,-w/2,0,   l/2,w/2,0,  -l/2,w/2,0,
            -l/2,-w/2,h,   l/2,-w/2,h,   l/2,w/2,h,  -l/2,w/2,h,
        ]
        i = [
            0,1,2, 2,3,0, 4,5,6, 6,7,4,
            0,1,5, 5,4,0, 2,3,7, 7,6,2,
            1,2,6, 6,5,1, 3,0,4, 4,7,3
        ]
        return self._vao(v, i)

    def _create_cylinder(self, r, w, seg=24):
        verts, idx = [], []
        for i in range(seg):
            a = 2*math.pi*i/seg
            x, y = r*math.cos(a), r*math.sin(a)
            verts += [x,y,-w/2, x,y,w/2]
            if i < seg-1:
                idx += [2*i,2*i+1,2*i+2, 2*i+1,2*i+3,2*i+2]
        return self._vao(verts, idx)

    def _vao(self, verts, idx):
        vbo = self.ctx.buffer(np.array(verts, dtype="f4"))
        ibo = self.ctx.buffer(np.array(idx, dtype="i4"))
        return self.ctx.vertex_array(
            self.program, [(vbo, "3f", "in_position")], ibo
        )

    # ------------------ Render ------------------

    def draw(self, vehicle, camera, width, height, dt):
        self.wheel_rotation += vehicle.v * dt / self.wheel_radius

        base = (
            Matrix44.from_translation([vehicle.x, vehicle.y, vehicle.z]) *
            Matrix44.from_z_rotation(vehicle.yaw)
        )

        self._draw_body(base, camera, width, height)
        self._draw_wheels(base, vehicle.steer, camera, width, height)

    def _draw_body(self, base, cam, w, h):
        mvp = cam.get_projection(w,h) * cam.get_view_matrix() * base
        self.program["MVP"].write(mvp.astype("f4").tobytes())
        self.program["color"].value = (0.1, 0.6, 1.0)
        self.body_vao.render()

    def _draw_wheels(self, base, steer, cam, w, h):
        offsets = [
            (+self.wheel_base/2, +self.track/2),
            (+self.wheel_base/2, -self.track/2),
            (-self.wheel_base/2, +self.track/2),
            (-self.wheel_base/2, -self.track/2),
        ]

        for i,(x,y) in enumerate(offsets):
            rot = Matrix44.from_x_rotation(self.wheel_rotation)
            if i < 2:
                rot = Matrix44.from_z_rotation(steer) * rot

            model = base * Matrix44.from_translation([x,y,self.wheel_radius]) * rot
            mvp = cam.get_projection(w,h) * cam.get_view_matrix() * model
            self.program["MVP"].write(mvp.astype("f4").tobytes())
            self.program["color"].value = (0.05, 0.05, 0.05)
            self.wheel_vao.render()
