from vpython import sphere, vector, color, rate, canvas, label, scene
import random
import time

# -------------------------
# 3D Scene
# -------------------------
scene = canvas(title='3D Cellular Simulation',
               width=1920, height=1080,
               center=vector(0,0,0),
               background=color.black,
               autoscale=False)
scene.fullscreen = True

# Camera settings
scene.forward = vector(-1,-0.3,-1)
scene.up = vector(0,1,0)
scene.range = 10

# Zoom limits
scene.userspin = True
scene.userzoom = True
min_range = 5
max_range = 15

# Title label (top-left)
scene_title = label(pos=vector(-8,7,0), text='3D Cell Division Simulation',
                    xoffset=0, yoffset=0, height=45, box=False,
                    color=color.white, opacity=0.0)

# Timer label (top-right)
timer_label = label(pos=vector(8,7,0), text='Time: 0 s', height=35,
                    box=True, color=color.white, opacity=0.25)

# -------------------------
# Cell and Organelles
# -------------------------
cell = sphere(canvas=scene, pos=vector(0,0,0), radius=5, color=color.cyan, opacity=0.25)

# Mitochondria and labels
mitochondria_left = []
mitochondria_right = []
mito_labels_left = []
mito_labels_right = []

for _ in range(12):
    pos = vector(random.uniform(-2.5,-0.8), random.uniform(-1.5,1.5), random.uniform(-1.5,1.5))
    mito = sphere(canvas=scene, pos=pos, radius=0.5, color=color.red)
    mitochondria_left.append(mito)
    mito_labels_left.append(label(pos=mito.pos + vector(0,0.9,0), text='M',
                                  xoffset=0, yoffset=0, height=22,
                                  box=True, color=color.red, opacity=0.4))

for _ in range(12):
    pos = vector(random.uniform(0.8,2.5), random.uniform(-1.5,1.5), random.uniform(-1.5,1.5))
    mito = sphere(canvas=scene, pos=pos, radius=0.5, color=color.red)
    mitochondria_right.append(mito)
    mito_labels_right.append(label(pos=mito.pos + vector(0,0.9,0), text='M',
                                   xoffset=0, yoffset=0, height=22,
                                   box=True, color=color.red, opacity=0.4))

# Endoplasmic Reticulum (ER) and labels
er_list = []
er_labels = []
for _ in range(10):
    pos = vector(random.uniform(-2,2), random.uniform(-1.5,1.5), random.uniform(-1.5,1.5))
    er = sphere(canvas=scene, pos=pos, radius=0.3, color=color.orange)
    er_list.append(er)
    er_labels.append(label(pos=er.pos + vector(0,0.75,0), text='ER',
                           xoffset=0, yoffset=0, height=18,
                           box=True, color=color.orange, opacity=0.4))

# -------------------------
# Animation delay
# -------------------------
time.sleep(2)

# -------------------------
# Cell Division Animation
# -------------------------
steps = 250
for t in range(steps):
    rate(25)

    # Zoom limit check
    if scene.range < min_range: scene.range = min_range
    elif scene.range > max_range: scene.range = max_range

    # Update timer
    timer_label.text = f"Time: {t//25} s"

    # Mitochondria movement
    for i, mito in enumerate(mitochondria_left):
        move = vector(random.uniform(-0.011,-0.008),
                      random.uniform(-0.008,0.008),
                      random.uniform(-0.008,0.008))
        new_pos = mito.pos + move
        if new_pos.x > -0.5: new_pos.x = -0.5
        mito.pos = new_pos
        mito_labels_left[i].pos = mito.pos + vector(0,0.9,0)

    for i, mito in enumerate(mitochondria_right):
        move = vector(random.uniform(0.008,0.011),
                      random.uniform(-0.008,0.008),
                      random.uniform(-0.008,0.008))
        new_pos = mito.pos + move
        if new_pos.x < 0.5: new_pos.x = 0.5
        mito.pos = new_pos
        mito_labels_right[i].pos = mito.pos + vector(0,0.9,0)

    # ER movement
    for i, er in enumerate(er_list):
        move = vector(random.uniform(-0.011,0.011),
                      random.uniform(-0.011,0.011),
                      random.uniform(-0.011,0.011))
        new_pos = er.pos + move
        new_pos.x = max(min(new_pos.x,2), -2)
        new_pos.y = max(min(new_pos.y,1.5), -1.5)
        new_pos.z = max(min(new_pos.z,1.5), -1.5)
        er.pos = new_pos
        er_labels[i].pos = er.pos + vector(0,0.75,0)

    # Cell membrane expansion/contraction
    if t < steps//2: cell.radius += 0.015
    else: cell.radius -= 0.015

# -------------------------
# Animation complete: organelles fixed
# -------------------------
while True:
    rate(60)
    if scene.range < min_range: scene.range = min_range
    elif scene.range > max_range: scene.range = max_range
