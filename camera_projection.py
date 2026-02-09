import sys
import math
import numpy as np

try:
    from OpenGL.GL import *
    from OpenGL.GLU import *
    from OpenGL.GLUT import *
except ImportError:
    print("ERROR: PyOpenGL is not installed!")
    print("Please run: pip install PyOpenGL PyOpenGL_accelerate numpy")
    sys.exit(1)

WINDOW_WIDTH = 1100
WINDOW_HEIGHT = 750
WINDOW_TITLE = b"Camera & Projection Transformation | Computer Graphics"

# Camera parameters
camera_pos = np.array([5.0, 4.0, 8.0])
camera_front = np.array([0.0, 0.0, -1.0])
camera_up = np.array([0.0, 1.0, 0.0])
camera_right = np.array([1.0, 0.0, 0.0])
yaw = -90.0
pitch = -20.0

move_speed = 0.3
rotation_speed = 3.0
mouse_sensitivity = 0.3

use_perspective = True

ortho_size = 8.0

rotation_angle = 0.0

mouse_last_x = WINDOW_WIDTH // 2
mouse_last_y = WINDOW_HEIGHT // 2
mouse_dragging = False

show_cube = True
show_pyramid = True
show_sphere = False


def normalize(v):
    norm = np.linalg.norm(v)
    return v / norm if norm != 0 else v


def cross_product(a, b):
    return np.cross(a, b)

def update_camera_vectors():
    global camera_front, camera_right, camera_up
    
    yaw_rad = math.radians(yaw)
    pitch_rad = math.radians(pitch)
    
    front = np.array([
        math.cos(pitch_rad) * math.cos(yaw_rad),
        math.sin(pitch_rad),
        math.cos(pitch_rad) * math.sin(yaw_rad)
    ])
    
    camera_front = normalize(front)
    world_up = np.array([0.0, 1.0, 0.0])
    camera_right = normalize(cross_product(camera_front, world_up))
    camera_up = normalize(cross_product(camera_right, camera_front))


def apply_camera():
    center = camera_pos + camera_front
    gluLookAt(
        camera_pos[0], camera_pos[1], camera_pos[2],
        center[0], center[1], center[2],
        camera_up[0], camera_up[1], camera_up[2]
    )


def reset_camera():
    global camera_pos, yaw, pitch, ortho_size
    camera_pos = np.array([5.0, 4.0, 8.0])
    yaw = -90.0
    pitch = -20.0
    ortho_size = 8.0
    update_camera_vectors()

def apply_projection():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    
    aspect = WINDOW_WIDTH / WINDOW_HEIGHT
    
    if use_perspective:
        gluPerspective(60.0, aspect, 0.1, 100.0)
    else:
        glOrtho(-ortho_size * aspect, ortho_size * aspect,
                -ortho_size, ortho_size, 0.1, 100.0)
    
    glMatrixMode(GL_MODELVIEW)

def draw_axes():
    axis_length = 5.0
    
    glLineWidth(2.5)
    glBegin(GL_LINES)
    
    glColor3f(1.0, 0.0, 0.0)
    glVertex3f(0, 0, 0)
    glVertex3f(axis_length, 0, 0)
    
    glColor3f(0.0, 1.0, 0.0)
    glVertex3f(0, 0, 0)
    glVertex3f(0, axis_length, 0)
    
    glColor3f(0.0, 0.0, 1.0)
    glVertex3f(0, 0, 0)
    glVertex3f(0, 0, axis_length)
    
    glEnd()
    
    glColor3f(1.0, 0.0, 0.0)
    draw_text_3d(axis_length + 0.3, 0, 0, "X")
    glColor3f(0.0, 1.0, 0.0)
    draw_text_3d(0, axis_length + 0.3, 0, "Y")
    glColor3f(0.0, 0.0, 1.0)
    draw_text_3d(0, 0, axis_length + 0.3, "Z")
    
    for pos, axis in [((axis_length, 0, 0), 0), ((0, axis_length, 0), 1), ((0, 0, axis_length), 2)]:
        glPushMatrix()
        glTranslatef(*pos)
        if axis == 0:
            glColor3f(1, 0, 0)
            glRotatef(90, 0, 1, 0)
        elif axis == 1:
            glColor3f(0, 1, 0)
            glRotatef(-90, 1, 0, 0)
        else:
            glColor3f(0, 0, 1)
        glutSolidCone(0.1, 0.3, 16, 4)
        glPopMatrix()


def draw_grid():
    glColor3f(0.35, 0.35, 0.4)
    glLineWidth(1.0)
    
    glBegin(GL_LINES)
    for i in range(-20, 21):
        glVertex3f(i, 0, -20)
        glVertex3f(i, 0, 20)
        glVertex3f(-20, 0, i)
        glVertex3f(20, 0, i)
    glEnd()


def draw_cube():
    if not show_cube:
        return
    
    glPushMatrix()
    glTranslatef(0, 1, 0)
    
    draw_local_axes(3.5)
    
    glRotatef(rotation_angle, 0.5, 1.0, 0.3)
    
    vertices = [
        [-1,-1,-1], [1,-1,-1], [1,1,-1], [-1,1,-1],
        [-1,-1,1], [1,-1,1], [1,1,1], [-1,1,1]
    ]
    
    faces = [
        ([0,1,2,3], [1.0, 0.3, 0.3]),
        ([4,5,6,7], [0.3, 1.0, 0.3]), 
        ([0,4,7,3], [0.3, 0.3, 1.0]), 
        ([1,5,6,2], [1.0, 1.0, 0.3]),
        ([3,2,6,7], [1.0, 0.3, 1.0]),  
        ([0,1,5,4], [0.3, 1.0, 1.0])  
    ]
    
    glBegin(GL_QUADS)
    for verts, color in faces:
        glColor3f(*color)
        for v in verts:
            glVertex3f(*vertices[v])
    glEnd()
    
    glColor3f(0, 0, 0)
    glLineWidth(2)
    edges = [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
    glBegin(GL_LINES)
    for e in edges:
        for v in e:
            glVertex3f(*vertices[v])
    glEnd()
    
    glPopMatrix()


def draw_pyramid():
    if not show_pyramid:
        return
    
    glPushMatrix()
    glTranslatef(6, 0, 0)
    
    draw_local_axes(3.5)
    
    base = [[-1,0,-1], [1,0,-1], [1,0,1], [-1,0,1]]
    apex = [0, 2, 0]
    colors = [[1.0,0.5,0.0], [0.8,0.4,0.0], [1.0,0.6,0.2], [0.9,0.5,0.1]]
    
    glBegin(GL_TRIANGLES)
    for i in range(4):
        glColor3f(*colors[i])
        glVertex3f(*base[i])
        glVertex3f(*base[(i+1)%4])
        glVertex3f(*apex)
    glEnd()
    
    glColor3f(0.7, 0.3, 0.0)
    glBegin(GL_QUADS)
    for v in base:
        glVertex3f(*v)
    glEnd()
    
    glColor3f(0, 0, 0)
    glLineWidth(2)
    glBegin(GL_LINES)
    for i in range(4):
        glVertex3f(*base[i])
        glVertex3f(*base[(i+1)%4])
        glVertex3f(*base[i])
        glVertex3f(*apex)
    glEnd()
    
    glPopMatrix()


def draw_local_axes(length=1.5):
    glLineWidth(3.0)
    glBegin(GL_LINES)
    
    glColor3f(1.0, 0.0, 0.0)
    glVertex3f(0, 0, 0)
    glVertex3f(length, 0, 0)
    
    glColor3f(0.0, 1.0, 0.0)
    glVertex3f(0, 0, 0)
    glVertex3f(0, length, 0)
    
    glColor3f(0.0, 0.0, 1.0)
    glVertex3f(0, 0, 0)
    glVertex3f(0, 0, length)
    
    glEnd()
    
    for pos, axis in [((length, 0, 0), 0), ((0, length, 0), 1), ((0, 0, length), 2)]:
        glPushMatrix()
        glTranslatef(*pos)
        if axis == 0:
            glColor3f(1, 0, 0)
            glRotatef(90, 0, 1, 0)
        elif axis == 1:
            glColor3f(0, 1, 0)
            glRotatef(-90, 1, 0, 0)
        else:
            glColor3f(0, 0, 1)
        glutSolidCone(0.12, 0.3, 16, 4)
        glPopMatrix()


def draw_sphere():
    if not show_sphere:
        return
    
    glPushMatrix()
    glTranslatef(-5, 1.5, 0)
    
    draw_local_axes(3.5)
    
    glRotatef(rotation_angle * 0.5, 0, 1, 0)
    
    glColor3f(0.4, 0.8, 1.0)
    glutSolidSphere(1.2, 32, 24)
    
    glColor3f(0.1, 0.3, 0.5)
    glLineWidth(1.0)
    glutWireSphere(1.21, 16, 12)
    
    glPopMatrix()


def draw_text_3d(x, y, z, text):
    glRasterPos3f(x, y, z)
    for c in text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(c))


def draw_text_2d(x, y, text, font=GLUT_BITMAP_HELVETICA_12):
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, WINDOW_WIDTH, 0, WINDOW_HEIGHT)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    
    glRasterPos2f(x, y)
    for c in text:
        glutBitmapCharacter(font, ord(c))
    
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)


def draw_info_panel():
    x = 15
    y = WINDOW_HEIGHT - 30
    h = 18
    
    glColor3f(0.2, 0.8, 1.0)
    draw_text_2d(x, y, "CAMERA & PROJECTION VISUALIZATION", GLUT_BITMAP_HELVETICA_18)
    y -= h + 5
    
    glColor3f(0.4, 0.4, 0.5)
    draw_text_2d(x, y, "─" * 40)
    y -= h + 3
    
    if use_perspective:
        glColor3f(0.3, 1.0, 0.5)
        draw_text_2d(x, y, "Projection: PERSPECTIVE", GLUT_BITMAP_HELVETICA_18)
        y -= h
        glColor3f(0.6, 0.7, 0.6)
        draw_text_2d(x + 10, y, "Formula: x' = x/z,  y' = y/z")
    else:
        glColor3f(1.0, 0.8, 0.2)
        draw_text_2d(x, y, "Projection: ORTHOGRAPHIC", GLUT_BITMAP_HELVETICA_18)
        y -= h
        glColor3f(0.7, 0.7, 0.5)
        draw_text_2d(x + 10, y, f"Formula: xp = x,  yp = y  |  Zoom: {8.0/ortho_size:.1f}x")
    y -= h + 8
    
    glColor3f(0.9, 0.9, 0.9)
    draw_text_2d(x, y, "CAMERA")
    y -= h
    glColor3f(0.7, 0.7, 0.8)
    draw_text_2d(x + 10, y, f"Position: ({camera_pos[0]:.1f}, {camera_pos[1]:.1f}, {camera_pos[2]:.1f})")
    y -= h
    draw_text_2d(x + 10, y, f"Yaw: {yaw:.0f}   Pitch: {pitch:.0f}")
    y -= h + 8
    
    glColor3f(0.9, 0.9, 0.9)
    draw_text_2d(x, y, "SHAPES (1-3 to toggle)")
    y -= h
    
    shapes = [("1:Cube", show_cube), ("2:Pyramid", show_pyramid), 
              ("3:Sphere", show_sphere)]
    shape_x = x + 10
    for name, on in shapes:
        glColor3f(0.3, 0.9, 0.4) if on else glColor3f(0.5, 0.5, 0.5)
        draw_text_2d(shape_x, y, f"[{name}]")
        shape_x += 100
    y -= h + 8
    
    glColor3f(0.9, 0.9, 0.9)
    draw_text_2d(x, y, "VIEW MATRIX")
    y -= h
    glColor3f(0.6, 0.7, 0.6)
    draw_text_2d(x + 10, y, "gluLookAt(eye, center, up)")
    
    glColor3f(0.5, 0.5, 0.6)
    draw_text_2d(15, 35, "Move: W/S/A/D/Q/E  |  Rotate: Arrows / Mouse Drag  |  Zoom: Scroll")
    glColor3f(0.7, 0.6, 0.4)
    draw_text_2d(15, 18, "[P] Toggle Projection  |  [R] Reset Camera  |  [ESC] Exit")

def display():
    global rotation_angle
    
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    apply_projection()
    glLoadIdentity()
    apply_camera()
    
    draw_grid()
    draw_cube()
    draw_pyramid()
    draw_sphere()
    
    glDisable(GL_DEPTH_TEST)
    draw_info_panel()
    glEnable(GL_DEPTH_TEST)
    
    rotation_angle = (rotation_angle + 0.5) % 360
    glutSwapBuffers()


def reshape(w, h):
    global WINDOW_WIDTH, WINDOW_HEIGHT
    WINDOW_WIDTH, WINDOW_HEIGHT = w, max(h, 1)
    glViewport(0, 0, w, h)


def keyboard(key, x, y):
    global camera_pos, use_perspective
    global show_cube, show_pyramid, show_sphere, show_teapot
    
    k = key.decode('utf-8').lower()
    
    if k == '\x1b':
        sys.exit(0)
    elif k == 'w':
        camera_pos += camera_front * move_speed
    elif k == 's':
        camera_pos -= camera_front * move_speed
    elif k == 'a':
        camera_pos -= camera_right * move_speed
    elif k == 'd':
        camera_pos += camera_right * move_speed
    elif k == 'q':
        camera_pos += camera_up * move_speed
    elif k == 'e':
        camera_pos -= camera_up * move_speed
    elif k == 'p':
        use_perspective = not use_perspective
        print(f"Projection: {'PERSPECTIVE (x\'=x/z)' if use_perspective else 'ORTHOGRAPHIC (xp=x)'}")
    elif k == 'r':
        reset_camera()
        print("Camera reset")
    elif k == '1':
        show_cube = not show_cube
    elif k == '2':
        show_pyramid = not show_pyramid
    elif k == '3':
        show_sphere = not show_sphere
    
    glutPostRedisplay()


def special_keys(key, x, y):
    global yaw, pitch
    
    if key == GLUT_KEY_LEFT:
        yaw -= rotation_speed
    elif key == GLUT_KEY_RIGHT:
        yaw += rotation_speed
    elif key == GLUT_KEY_UP:
        pitch = min(pitch + rotation_speed, 89)
    elif key == GLUT_KEY_DOWN:
        pitch = max(pitch - rotation_speed, -89)
    
    update_camera_vectors()
    glutPostRedisplay()


def mouse_button(button, state, x, y):
    global mouse_dragging, mouse_last_x, mouse_last_y, camera_pos, ortho_size
    
    if button == GLUT_LEFT_BUTTON:
        mouse_dragging = (state == GLUT_DOWN)
        mouse_last_x, mouse_last_y = x, y
    
    elif button == 3: 
        if use_perspective:
            camera_pos += camera_front * move_speed * 2
        else:
            ortho_size = max(1.0, ortho_size - 0.5) 
    elif button == 4: 
        if use_perspective:
            camera_pos -= camera_front * move_speed * 2
        else:
            ortho_size = min(30.0, ortho_size + 0.5) 
        glutPostRedisplay()


def mouse_motion(x, y):
    global yaw, pitch, mouse_last_x, mouse_last_y
    
    if not mouse_dragging:
        return
    
    dx = x - mouse_last_x
    dy = mouse_last_y - y
    mouse_last_x, mouse_last_y = x, y
    
    yaw += dx * mouse_sensitivity
    pitch = max(-89, min(89, pitch + dy * mouse_sensitivity))
    
    update_camera_vectors()
    glutPostRedisplay()


def idle():
    glutPostRedisplay()


def init_opengl():
    glClearColor(0.1, 0.1, 0.13, 1.0)
    glEnable(GL_DEPTH_TEST)
    glShadeModel(GL_SMOOTH)
    
    update_camera_vectors()
    
    print("  CAMERA & PROJECTION TRANSFORMATION VISUALIZATION")
    print("  Homraj Shahi, Shreyash Mahato - Kathmandu University")
    print("\n  Controls:")
    print("    W/S/A/D/Q/E  - Move camera")
    print("    Arrow Keys   - Rotate camera")
    print("    Mouse Drag   - Rotate camera")
    print("    Scroll       - Zoom in/out")
    print("    1/2/3        - Toggle shapes (Cube/Pyramid/Sphere)")
    print("    P            - Toggle projection (Perspective/Ortho)")
    print("    R            - Reset camera")
    print("    ESC          - Exit")
    print("\n  Mathematical Concepts:")
    print("    Perspective:  x' = x/z,  y' = y/z")
    print("    Orthographic: xp = x,    yp = y")
    print("    View Matrix:  gluLookAt(eye, center, up)")


def main():
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(WINDOW_WIDTH, WINDOW_HEIGHT)
    glutInitWindowPosition(100, 50)
    glutCreateWindow(WINDOW_TITLE)
    
    init_opengl()
    
    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glutKeyboardFunc(keyboard)
    glutSpecialFunc(special_keys)
    glutMouseFunc(mouse_button)
    glutMotionFunc(mouse_motion)
    glutIdleFunc(idle)
    
    glutMainLoop()


if __name__ == "__main__":
    main()
