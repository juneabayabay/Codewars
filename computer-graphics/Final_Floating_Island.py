
import math
import random
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# ============================================================
# IT2202 FINALS PERFORMANCE TASK
# ENHANCED 3D FLOATING ISLAND
# ============================================================

pygame.init()

WIDTH, HEIGHT = 1000, 700
pygame.display.set_mode((WIDTH, HEIGHT), DOUBLEBUF | OPENGL)
pygame.display.set_caption("IT2202 FINALS - Enhanced Floating Island")

glEnable(GL_DEPTH_TEST)
glEnable(GL_NORMALIZE)
glEnable(GL_LIGHTING)
glEnable(GL_LIGHT0)
glEnable(GL_LIGHT1)
glEnable(GL_COLOR_MATERIAL)
glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)
glShadeModel(GL_SMOOTH)
glClearColor(0.22, 0.55, 0.85, 1)

quad = gluNewQuadric()
gluQuadricNormals(quad, GLU_SMOOTH)

cam_yaw = 22.0
cam_pitch = 34.0
cam_dist = 24.0

# ============================================================
# 1. PROCEDURAL TEXTURES
# Automatically creates grass.jpg, rock.jpg and wood.jpg
# ============================================================

def create_texture(kind, filename, size=256):
    surface = pygame.Surface((size, size))
    random.seed(25 if kind == "grass" else 45)

    if kind == "grass":
        for y in range(size):
            for x in range(size):
                v = random.randint(-20, 20)
                surface.set_at((x, y), (
                    max(0, 65 + v),
                    max(0, 135 + v),
                    max(0, 45 + v)
                ))

        for _ in range(1800):
            x = random.randrange(size)
            y = random.randrange(size)
            pygame.draw.line(
                surface,
                (90, 170, 65),
                (x, y),
                (x + random.randint(-2, 2),
                 y - random.randint(2, 7)),
                1
            )

    elif kind == "rock":
        for y in range(size):
            for x in range(size):
                v = random.randint(-30, 30)
                surface.set_at((x, y), (
                    110 + v, 110 + v, 115 + v
                ))

        for _ in range(400):
            x = random.randrange(size)
            y = random.randrange(size)
            shade = random.randint(65, 145)
            pygame.draw.circle(
                surface, (shade, shade, shade),
                (x, y), random.randint(2, 6)
            )

    else:
        surface.fill((110, 65, 30))
        for y in range(0, size, 12):
            pygame.draw.line(
                surface, (165, 110, 55),
                (0, y), (size, y), 3
            )

    pygame.image.save(surface, filename)

    texture = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, texture)

    pixels = pygame.image.tostring(surface, "RGB", True)

    glTexImage2D(
        GL_TEXTURE_2D, 0, GL_RGB,
        size, size, 0,
        GL_RGB, GL_UNSIGNED_BYTE, pixels
    )

    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT)

    return texture


grass_texture = create_texture("grass", "grass.jpg")
rock_texture = create_texture("rock", "rock.jpg")
wood_texture = create_texture("wood", "wood.jpg")


# ============================================================
# 2. MATERIAL PROPERTIES
# ============================================================

def set_material(color, shine=20, specular=0.15):
    glColor3f(*color)
    glMaterialfv(
        GL_FRONT_AND_BACK, GL_SPECULAR,
        (specular, specular, specular, 1)
    )
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, shine)


ROCK = (0.55, 0.55, 0.58)
GRASS = (0.30, 0.65, 0.24)
WATER = (0.12, 0.72, 0.90)
WOOD = (0.60, 0.35, 0.16)
CREAM = (0.93, 0.86, 0.72)
ROOF = (0.65, 0.27, 0.16)
TRUNK = (0.38, 0.22, 0.12)
LEAF = (0.15, 0.48, 0.18)


# ============================================================
# 3. LIGHTING
# ============================================================

def apply_lighting():
    glLightfv(GL_LIGHT0, GL_POSITION, (10, 18, 8, 1))
    glLightfv(GL_LIGHT0, GL_DIFFUSE, (1.0, 0.92, 0.78, 1))
    glLightfv(GL_LIGHT0, GL_AMBIENT, (0.28, 0.28, 0.30, 1))
    glLightfv(GL_LIGHT0, GL_SPECULAR, (0.8, 0.8, 0.8, 1))

    glLightfv(GL_LIGHT1, GL_POSITION, (-12, 8, -8, 1))
    glLightfv(GL_LIGHT1, GL_DIFFUSE, (0.28, 0.40, 0.65, 1))
    glLightfv(GL_LIGHT1, GL_AMBIENT, (0.12, 0.14, 0.20, 1))

    glLightModelfv(
        GL_LIGHT_MODEL_AMBIENT,
        (0.28, 0.28, 0.32, 1)
    )


# ============================================================
# 4. CAMERA
# ============================================================

def apply_camera():
    pitch = max(5, min(85, cam_pitch))
    yaw = math.radians(cam_yaw)
    pitch_r = math.radians(pitch)

    x = cam_dist * math.cos(pitch_r) * math.sin(yaw)
    y = cam_dist * math.sin(pitch_r)
    z = cam_dist * math.cos(pitch_r) * math.cos(yaw)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(40, WIDTH / HEIGHT, 0.1, 180)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    gluLookAt(x, y, z, 0, 2.2, 0, 0, 1, 0)


# ============================================================
# 5. 3D OBJECTS
# ============================================================

def draw_cube():
    vertices = [
        (-1,-1,1), (1,-1,1), (1,1,1), (-1,1,1),
        (-1,-1,-1), (1,-1,-1), (1,1,-1), (-1,1,-1)
    ]

    faces = [
        (0,1,2,3,(0,0,1)),
        (5,4,7,6,(0,0,-1)),
        (4,0,3,7,(-1,0,0)),
        (1,5,6,2,(1,0,0)),
        (3,2,6,7,(0,1,0)),
        (4,5,1,0,(0,-1,0))
    ]

    glBegin(GL_QUADS)

    for a,b,c,d,n in faces:
        glNormal3f(*n)
        for v, uv in zip(
            (a,b,c,d),
            ((0,0),(1,0),(1,1),(0,1))
        ):
            glTexCoord2f(*uv)
            glVertex3fv(vertices[v])

    glEnd()


def draw_sphere():
    gluSphere(quad, 1, 28, 20)


def draw_cylinder():
    glPushMatrix()
    glRotatef(-90, 1, 0, 0)
    gluCylinder(quad, 0.4, 0.4, 1.5, 28, 6)
    gluDisk(quad, 0, 0.4, 28, 1)
    glTranslatef(0, 0, 1.5)
    gluDisk(quad, 0, 0.4, 28, 1)
    glPopMatrix()


def draw_cone():
    glPushMatrix()
    glRotatef(-90, 1, 0, 0)
    gluCylinder(quad, 0.55, 0, 1.3, 28, 6)
    gluDisk(quad, 0, 0.55, 28, 1)
    glPopMatrix()


def draw_disk():
    glPushMatrix()
    glRotatef(-90, 1, 0, 0)
    gluDisk(quad, 0, 1, 48, 2)
    glPopMatrix()


def draw_water_ring():
    glPushMatrix()
    glRotatef(-90, 1, 0, 0)
    gluDisk(quad, 0.70, 1.0, 48, 2)
    glPopMatrix()


# ============================================================
# 6. SCENE GRAPH
# ============================================================

class Node:
    def __init__(
        self, name, draw_fn=None,
        pos=(0,0,0), rot=(0,0,1,0),
        scale=(1,1,1), color=(1,1,1),
        texture=None, shine=20
    ):
        self.name = name
        self.draw_fn = draw_fn
        self.pos = pos
        self.rot = rot
        self.scale = scale
        self.color = color
        self.texture = texture
        self.shine = shine
        self.children = []

    def add(self, child):
        self.children.append(child)
        return child

    def draw(self):
        glPushMatrix()
        glTranslatef(*self.pos)
        glRotatef(*self.rot)
        glScalef(*self.scale)

        if self.draw_fn:
            set_material(self.color, self.shine)

            if self.texture is not None:
                glEnable(GL_TEXTURE_2D)
                glBindTexture(GL_TEXTURE_2D, self.texture)

            self.draw_fn()

            if self.texture is not None:
                glDisable(GL_TEXTURE_2D)

        for child in self.children:
            child.draw()

        glPopMatrix()


# ============================================================
# 7. HOUSES
# ============================================================

def make_house(name, pos, size=1, rotation=0):
    house = Node(
        name, pos=pos,
        rot=(rotation,0,1,0),
        scale=(size,size,size)
    )

    house.add(Node(
        "Body", draw_cube,
        pos=(0,0.55,0),
        scale=(0.85,0.50,0.65),
        color=CREAM,
        shine=12
    ))

    house.add(Node(
        "Roof", draw_cone,
        pos=(0,1.02,0),
        scale=(1.15,0.52,1.05),
        color=ROOF,
        shine=18
    ))

    return house


# ============================================================
# 8. TREES
# ============================================================

def make_tree(name, pos, size=1):
    tree = Node(
        name, pos=pos,
        scale=(size,size,size)
    )

    tree.add(Node(
        "Trunk", draw_cylinder,
        scale=(0.10,0.65,0.10),
        color=TRUNK,
        texture=wood_texture
    ))

    tree.add(Node(
        "Leaves", draw_sphere,
        pos=(0,1.25,0),
        scale=(0.52,0.46,0.52),
        color=LEAF
    ))

    return tree


# ============================================================
# 9. MAIN FLOATING ISLAND
# ============================================================

world = Node("World")

island = world.add(Node("Main Island", pos=(0,0.4,0)))

# Hanging rock
island.add(Node(
    "Hanging Rock", draw_cone,
    pos=(0,1,0),
    rot=(180,1,0,0),
    scale=(5.5,5,5.5),
    color=ROCK,
    texture=rock_texture,
    shine=8
))

# Cliff
island.add(Node(
    "Cliff", draw_cylinder,
    pos=(0,1,0),
    scale=(5.2,2.15,5.2),
    color=ROCK,
    texture=rock_texture,
    shine=8
))

# Grass top
island.add(Node(
    "Grass Top", draw_disk,
    pos=(0,4.28,0),
    scale=(2.55,1,2.55),
    color=GRASS,
    texture=grass_texture,
    shine=5
))

# Houses
island.add(make_house(
    "Peak House", (0.15,4.28,-1.35), 0.68, 18
))

island.add(make_house(
    "Middle House", (-0.55,4.28,0.45), 0.95, -12
))

# Shed
island.add(Node(
    "Shed", draw_cube,
    pos=(1.45,4.44,0.95),
    scale=(0.32,0.14,0.20),
    color=WOOD,
    texture=wood_texture
))

# Chimney
island.add(Node(
    "Chimney", draw_cylinder,
    pos=(-1.25,4.28,-0.20),
    scale=(0.14,0.70,0.14),
    color=(0.35,0.30,0.28),
    texture=rock_texture
))

# Stairs
stairs = island.add(Node("Stairs", pos=(0.20,4.22,1.70)))

for i in range(12):
    t = i / 11

    stairs.add(Node(
        f"Step {i}", draw_cube,
        pos=(0.04*i,-2.55*t,1.35*t),
        scale=(0.28,0.04,0.20),
        color=WOOD,
        texture=wood_texture
    ))

# Upper trees
tree_data = [
    ("Tree 1",(-1.6,4.28,-1.35),0.62),
    ("Tree 2",(1.55,4.28,-1.20),0.52),
    ("Tree 3",(1.85,4.28,0.20),0.46),
    ("Tree 4",(-1.80,4.28,0.85),0.55),
    ("Tree 5",(0.85,4.28,1.55),0.44)
]

for name,pos,size in tree_data:
    island.add(make_tree(name,pos,size))


# ============================================================
# 10. LOWER GRASS AND WATER
# ============================================================

world.add(Node(
    "Lower Grass", draw_disk,
    pos=(0,1,0),
    scale=(5.10,1,5.10),
    color=GRASS,
    texture=grass_texture
))

world.add(Node(
    "Water Ring", draw_water_ring,
    pos=(0,1.08,0),
    scale=(4.35,1,4.35),
    color=WATER,
    shine=90
))


# ============================================================
# 11. LOWER TREES
# ============================================================

ring = world.add(Node("Lower Trees",pos=(0,1.05,0)))

for i,size in enumerate((0.70,0.55,0.62,0.48,0.58,0.50)):
    angle = math.radians(i*60+15)
    x = 4.35*math.cos(angle)
    z = 4.35*math.sin(angle)

    ring.add(make_tree(
        f"Ring Tree {i}",(x,0,z),size
    ))


# ============================================================
# 12. DISTANT FLOATING ISLAND
# ============================================================

far = world.add(Node(
    "Far Island",
    pos=(11.5,7.2,-16),
    scale=(0.28,0.28,0.28)
))

far.add(Node(
    "Far Rock",draw_cone,
    rot=(180,1,0,0),
    scale=(4.5,3.5,4.5),
    color=ROCK,
    texture=rock_texture
))

far.add(Node(
    "Far Grass",draw_cube,
    pos=(0,0.2,0),
    scale=(2.2,0.12,2.2),
    color=GRASS,
    texture=grass_texture
))

far.add(make_tree("Far Tree",(0.4,0.3,0.2),1.1))


# ============================================================
# 13. CLOUDS
# ============================================================

clouds = world.add(Node("Cloud Group",pos=(0,6,0)))

cloud_data = [
    (-8.5,2.5,-6,1.6),
    (9,1.8,-4,1.3),
    (2,-8.5,6,1.8)
]

for i,(x,y,z,size) in enumerate(cloud_data):
    cloud = clouds.add(Node(
        f"Cloud {i}",pos=(x,y,z)
    ))

    cloud.add(Node(
        "Puff 1",draw_sphere,
        scale=(size,0.70,1.1),
        color=(0.96,0.98,1)
    ))

    cloud.add(Node(
        "Puff 2",draw_sphere,
        pos=(1,0.15,0.2),
        scale=(1,0.55,0.85),
        color=(1,1,1)
    ))


# ============================================================
# 14. PROJECTED SHADOW EFFECTS
# ============================================================

def draw_shadow(x,z,sx,sz):
    glPushAttrib(GL_ENABLE_BIT | GL_CURRENT_BIT | GL_DEPTH_BUFFER_BIT)

    glDisable(GL_LIGHTING)
    glDisable(GL_TEXTURE_2D)

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA,GL_ONE_MINUS_SRC_ALPHA)
    glDepthMask(GL_FALSE)

    glColor4f(0.02,0.025,0.02,0.40)

    glPushMatrix()
    glTranslatef(x,4.695,z)
    glScalef(sx,0.012,sz)

    glBegin(GL_TRIANGLE_FAN)
    glVertex3f(0,0,0)

    for i in range(41):
        a = 2*math.pi*i/40
        glVertex3f(math.cos(a),0,math.sin(a))

    glEnd()

    glPopMatrix()

    glDepthMask(GL_TRUE)
    glPopAttrib()


def draw_shadows():
    draw_shadow(-0.2,-1.2,0.85,0.42)
    draw_shadow(0.8,-0.8,0.70,0.35)
    draw_shadow(-1.0,0.6,0.80,0.38)
    draw_shadow(0.2,0.4,0.95,0.55)
    draw_shadow(-0.5,-1.7,0.65,0.30)
    draw_shadow(1.4,0.9,0.55,0.28)


# ============================================================
# 15. SCREENSHOT
# ============================================================

def save_screenshot(filename="scene_after.png"):
    glReadBuffer(GL_FRONT)

    data = glReadPixels(
        0,0,WIDTH,HEIGHT,
        GL_RGB,GL_UNSIGNED_BYTE
    )

    surface = pygame.image.frombytes(
        data,(WIDTH,HEIGHT),"RGB"
    )

    surface = pygame.transform.flip(surface,False,True)
    pygame.image.save(surface,filename)

    print("Screenshot saved:",filename)


# ============================================================
# 16. MAIN LOOP
# ============================================================

clock = pygame.time.Clock()
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_p:
                save_screenshot("scene_after.png")

    keys = pygame.key.get_pressed()

    if keys[K_LEFT]:
        cam_yaw -= 1.5

    if keys[K_RIGHT]:
        cam_yaw += 1.5

    if keys[K_UP]:
        cam_pitch += 1.0

    if keys[K_DOWN]:
        cam_pitch -= 1.0

    if keys[K_w]:
        cam_dist = max(12,cam_dist-0.15)

    if keys[K_s]:
        cam_dist = min(45,cam_dist+0.15)

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    apply_camera()
    apply_lighting()

    world.draw()
    draw_shadows()

    pygame.display.flip()
    clock.tick(60)


# ============================================================
# 17. CLEANUP
# ============================================================

gluDeleteQuadric(quad)
pygame.quit()
