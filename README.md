# 3D Solar System Simulator

Interactive 3D solar system simulator built in Python using Ursina. The project uses simplified Newtonian gravity and vector math to animate planets orbiting the Sun in real time.

Users can:

* View a single planet orbiting the Sun
* View all planets at once
* Click planets to identify them
* Move around the scene with camera controls
* Explore a simplified 3D solar system

---

## Features

* Real-time 3D rendering
* Newtonian gravity simulation
* Interactive camera controls
* Clickable planets using colliders
* Planet selection by user input
* Option to display all planets or a single planet
* FPS counter for performance monitoring

---

## Technologies Used

* Python
* Ursina Engine
* Math library
* Vector-based motion and gravity calculations

---

## Installation

1. Clone the repository:

```bash
git clone <your-repo-url>
cd <your-repo-folder>
```

2. Install dependencies:

```bash
pip install ursina
```

3. Run the simulator:

```bash
python solar_system.py
```

---

## Controls

### Camera Controls

* Right click + drag: rotate camera
* Middle click + drag: pan camera
* Scroll wheel: zoom in and out

### Planet Selection

When starting the program, enter:

* A planet name such as `earth`, `mars`, or `jupiter`
* `all` to display all planets
* Press Enter with no input to display all planets

### Clicking Planets

Click any planet in the simulation window to display its name on the screen.

---

## Included Planets

* Mercury
* Venus
* Earth
* Mars
* Jupiter
* Saturn
* Uranus
* Neptune

---

## Notes

* This is a simplified simulation.
* Planets are currently affected only by the Sun's gravity.
* Planet-to-planet gravity is not included.
* Distances, speeds, and planet sizes are scaled for visualization rather than real-world accuracy.

---

## Future Improvements

Possible future additions:

* Planet labels above each planet
* Orbit trails
* Textures for planets
* Background stars
* Planet-to-planet gravity
* Pause and speed controls
* Camera follow mode
* More realistic orbital distances and speeds
