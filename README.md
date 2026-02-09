# Camera and Projection Transformation Visualization

## Project Overview

This project visually demonstrates **camera movement** and **projection transformations** using vector and matrix mathematics in computer graphics.

![OpenGL Window](https://img.shields.io/badge/OpenGL-Graphics-blue)
![Python](https://img.shields.io/badge/Python-3.x-green)

---

## 🎯 Objective

> To visually demonstrate camera movement and projection transformations using vector and matrix mathematics in computer graphics.

---

## 🧠 Concepts Demonstrated

### Computer Graphics
- **View (Camera) Transformation** - Moving and rotating the camera in 3D space
- **Projection Transformation** - Perspective and Orthographic projections
- **Graphics Pipeline** - How objects are transformed from world space to screen space

### Mathematics
- **Vector Normalization** - Converting vectors to unit length
- **Dot Product** - Calculating angles and projections
- **Cross Product** - Finding perpendicular vectors
- **Matrix Multiplication** - Applying transformations
- **Perspective Division** - Creating depth perception

---

## 🛠️ Technology Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.x |
| Graphics | PyOpenGL |
| Window/Input | GLUT |
| Math Operations | NumPy |

---

## 📦 Installation

### Step 1: Install Required Packages

```bash
pip install PyOpenGL PyOpenGL_accelerate numpy
```

Or using pip3:
```bash
pip3 install PyOpenGL PyOpenGL_accelerate numpy
```

### Step 2: Run the Program

```bash
cd project
python camera_projection.py
```

Or:
```bash
python3 camera_projection.py
```

---

## 🎮 Controls

| Key | Action |
|-----|--------|
| **W** | Move camera forward |
| **S** | Move camera backward |
| **A** | Move camera left |
| **D** | Move camera right |
| **Q** | Move camera up |
| **E** | Move camera down |
| **↑** | Rotate camera up (pitch) |
| **↓** | Rotate camera down (pitch) |
| **←** | Rotate camera left (yaw) |
| **→** | Rotate camera right (yaw) |
| **P** | Toggle projection (Perspective ↔ Orthographic) |
| **R** | Reset camera position |
| **ESC** | Exit program |

---

## 📐 Mathematical Concepts Explained

### 1. Vector Normalization

Converts a vector to unit length (magnitude = 1):

```
v_normalized = v / ||v||
where ||v|| = sqrt(x² + y² + z²)
```

### 2. Cross Product

Finds a vector perpendicular to two input vectors:

```
a × b = (a.y*b.z - a.z*b.y,
         a.z*b.x - a.x*b.z,
         a.x*b.y - a.y*b.x)
```

Used to calculate the camera's right vector from front and up vectors.

### 3. View Transformation (gluLookAt)

Creates a view matrix that transforms world coordinates to camera coordinates:

```
gluLookAt(eye_x, eye_y, eye_z,      // Camera position
          center_x, center_y, center_z,  // Look-at point
          up_x, up_y, up_z)              // Up direction
```

### 4. Projection Types

**Perspective Projection:**
- Objects farther away appear smaller
- Creates realistic 3D depth perception
- Uses a frustum (pyramid) viewing volume

**Orthographic Projection:**
- Objects maintain size regardless of distance
- No perspective distortion
- Uses a rectangular viewing volume

---

## 🖼️ Features

✅ 3D Coordinate Axes (X: Red, Y: Green, Z: Blue)
✅ Interactive Camera Movement
✅ Camera Rotation (Pitch & Yaw)
✅ Projection Switching (Perspective ↔ Orthographic)
✅ Animated Rotating Cube
✅ Static Pyramid
✅ Reference Grid
✅ Real-time Info Panel

---

## 📁 Project Structure

```
project/
├── camera_projection.py    # Main visualization program
├── README.md               # This documentation
└── requirements.txt        # Python dependencies
```

---

## 🔧 Troubleshooting

### "PyOpenGL not installed" error
```bash
pip install PyOpenGL PyOpenGL_accelerate numpy
```

### "GLUT not found" error (Linux)
```bash
sudo apt-get install freeglut3-dev
```

### "GLUT not found" error (macOS)
GLUT should be pre-installed. If not:
```bash
brew install freeglut
```

---

## 📚 References

- OpenGL Programming Guide (Red Book)
- Computer Graphics: Principles and Practice
- PyOpenGL Documentation

---

## 👨‍💻 Author

Computer Graphics Lab Project - Camera and Projection Transformation Visualization
