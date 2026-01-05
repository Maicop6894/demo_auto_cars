from PySide6.QtOpenGLWidgets import QOpenGLWidget
from PySide6.QtGui import QSurfaceFormat
from PySide6.QtCore import Qt

from OpenGL.GL import *
from OpenGL.GLU import gluPerspective, gluUnProject
import math
from models.road import Road
from models.vehicle import Vehicle
from controllers.mpc_controller import MPCController



class Renderer(QOpenGLWidget):
    def __init__(self, scene):
        super().__init__()
        self.scene = scene

        fmt = QSurfaceFormat()
        fmt.setDepthBufferSize(24)
        fmt.setVersion(2, 1)
        fmt.setProfile(QSurfaceFormat.CompatibilityProfile)
        self.setFormat(fmt)

        self.camera_dist = 20
        self.angle_x = 35
        self.angle_y = -45
        self.last_pos = None
        self.mpc = MPCController()

    # =========================
    def initializeGL(self):
        glEnable(GL_DEPTH_TEST)
        glClearColor(0.12, 0.12, 0.15, 1)

    def resizeGL(self, w, h):
        glViewport(0, 0, w, h)
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(60, w / max(h, 1), 0.1, 1000)

    def paintGL(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()

        glTranslatef(0, 0, -self.camera_dist)
        glRotatef(self.angle_x, 1, 0, 0)
        glRotatef(self.angle_y, 0, 0, 1)

        self.draw_grid()
        self.draw_axis()
        self.draw_objects()

    # =========================
    def draw_objects(self):
        for obj in self.scene.objects:
            if isinstance(obj,Road):
                self.draw_road(obj)
            elif isinstance(obj, Vehicle):
                self.draw_vehicle(obj)
                pred = self.mpc.predict_path(obj, self.scene.get_road())
                self.draw_prediction(pred)
            else:
                x, y, z = obj.position
                selected = (obj == self.scene.selected)
                self.draw_cube(x, y, z, selected)


    def draw_prediction(self, path):
        if path is None or len(path) == 0:
            return

        glColor3f(0.2, 1.0, 0.2)
        glBegin(GL_LINE_STRIP)
        for p in path:
            glVertex3f(p[0], p[1], p[2])
        glEnd()


    def draw_unit_cube(self):
        glBegin(GL_QUADS)

        # Front
        glVertex3f(-0.5, -0.5,  0.5)
        glVertex3f( 0.5, -0.5,  0.5)
        glVertex3f( 0.5,  0.5,  0.5)
        glVertex3f(-0.5,  0.5,  0.5)

        # Back
        glVertex3f(-0.5, -0.5, -0.5)
        glVertex3f(-0.5,  0.5, -0.5)
        glVertex3f( 0.5,  0.5, -0.5)
        glVertex3f( 0.5, -0.5, -0.5)

        # Left
        glVertex3f(-0.5, -0.5, -0.5)
        glVertex3f(-0.5, -0.5,  0.5)
        glVertex3f(-0.5,  0.5,  0.5)
        glVertex3f(-0.5,  0.5, -0.5)

        # Right
        glVertex3f( 0.5, -0.5, -0.5)
        glVertex3f( 0.5,  0.5, -0.5)
        glVertex3f( 0.5,  0.5,  0.5)
        glVertex3f( 0.5, -0.5,  0.5)

        # Top
        glVertex3f(-0.5,  0.5, -0.5)
        glVertex3f(-0.5,  0.5,  0.5)
        glVertex3f( 0.5,  0.5,  0.5)
        glVertex3f( 0.5,  0.5, -0.5)

        # Bottom
        glVertex3f(-0.5, -0.5, -0.5)
        glVertex3f( 0.5, -0.5, -0.5)
        glVertex3f( 0.5, -0.5,  0.5)
        glVertex3f(-0.5, -0.5,  0.5)

        glEnd()


    def draw_vehicle(self, v):
        glPushMatrix()

        glTranslatef(v.position[0], v.position[1], v.position[2])
        glRotatef(v.yaw, 0, 0, 1)

        # Body
        glPushMatrix()
        glColor3f(0.2, 0.6, 1.0)
        glScalef(2.5, 1.2, 0.5)
        self.draw_unit_cube()
        glPopMatrix()

        # Wheels
        offsets = [
            (1.0, 0.7), (1.0, -0.7),
            (-1.0, 0.7), (-1.0, -0.7)
        ]

        for ox, oy in offsets:
            glPushMatrix()
            glTranslatef(ox, oy, -0.35)
            glRotatef(v.wheel_angle, 0, 1, 0)
            glScalef(0.4, 0.25, 0.25)
            glColor3f(0.1, 0.1, 0.1)
            self.draw_unit_cube()
            glPopMatrix()

        glPopMatrix()



    def draw_road(self, road):
        center = road.centerline()
        left, right = road.boundaries()

        # Centerline
        glColor3f(1, 1, 1)
        glBegin(GL_LINE_STRIP)
        for p in center:
            glVertex3f(p[0], p[1], p[2])
        glEnd()

        # Boundaries
        glColor3f(0.8, 0.8, 0.1)
        glBegin(GL_LINE_STRIP)
        for p in left:
            glVertex3f(p[0], p[1], p[2])
        glEnd()

        glBegin(GL_LINE_STRIP)
        for p in right:
            glVertex3f(p[0], p[1], p[2])
        glEnd()

    def draw_cube(self, x, y, z, selected=False, size=1):
        s = size / 2
        glPushMatrix()
        glTranslatef(x, y, z + s)

        if selected:
            glColor3f(1, 0.4, 0.1)
        else:
            glColor3f(0.8, 0.8, 0.2)

        glBegin(GL_QUADS)
        glVertex3f(-s, -s, s)
        glVertex3f(s, -s, s)
        glVertex3f(s, s, s)
        glVertex3f(-s, s, s)
        glEnd()

        glPopMatrix()

    # =========================
    def draw_grid(self, size=30):
        glColor3f(0.35, 0.35, 0.35)
        glBegin(GL_LINES)
        for i in range(-size, size + 1):
            glVertex3f(i, -size, 0)
            glVertex3f(i, size, 0)
            glVertex3f(-size, i, 0)
            glVertex3f(size, i, 0)
        glEnd()

    def draw_axis(self):
        glBegin(GL_LINES)
        glColor3f(1, 0, 0)
        glVertex3f(0, 0, 0)
        glVertex3f(5, 0, 0)
        glColor3f(0, 1, 0)
        glVertex3f(0, 0, 0)
        glVertex3f(0, 5, 0)
        glColor3f(0, 0, 1)
        glVertex3f(0, 0, 0)
        glVertex3f(0, 0, 5)
        glEnd()

    # =========================
    # CLICK PICK (SIMPLE)
    # =========================
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.pick_object(event.position().x(), event.position().y())
        self.last_pos = event.position()

    def pick_object(self, mx, my):
        w, h = self.width(), self.height()

        for obj in self.scene.objects:
            x, y, _ = obj.position
            sx = w / 2 + x * 20
            sy = h / 2 - y * 20
            if abs(mx - sx) < 20 and abs(my - sy) < 20:
                self.scene.select(obj)
                self.update()
                return

        self.scene.select(None)
        self.update()

    # =========================
    def mouseMoveEvent(self, event):
        if self.last_pos:
            dx = event.position().x() - self.last_pos.x()
            dy = event.position().y() - self.last_pos.y()
            self.angle_y += dx * 0.4
            self.angle_x += dy * 0.4
            self.last_pos = event.position()
            self.update()

    def wheelEvent(self, event):
        self.camera_dist -= event.angleDelta().y() * 0.01
        self.camera_dist = max(5, min(80, self.camera_dist))
        self.update()
