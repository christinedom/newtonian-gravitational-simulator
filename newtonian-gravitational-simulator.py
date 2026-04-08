from ursina import *
import math

app = Ursina()

G = 0.1
dt = 0.01

class Planet(Entity):
    def __init__(self, position, velocity, mass, scale, color_value, name="", **kwargs):
        super().__init__(
            model='sphere',
            color=color_value,
            scale=scale,
            position=position,
            collider='sphere',
            **kwargs
        )
        self.velocity = velocity
        self.mass = mass
        self.name = name

planet_data = {
    "mercury": {"distance": 4,  "speed": 15,  "scale": 0.20, "color": color.gray},
    "venus":   {"distance": 6,  "speed": 12,  "scale": 0.35, "color": color.orange},
    "earth":   {"distance": 8,  "speed": 10,  "scale": 0.38, "color": color.blue},
    "mars":    {"distance": 10, "speed": 8,   "scale": 0.30, "color": color.red},
    "jupiter": {"distance": 14, "speed": 6,   "scale": 0.90, "color": color.brown},
    "saturn":  {"distance": 18, "speed": 5,   "scale": 0.80, "color": color.yellow},
    "uranus":  {"distance": 22, "speed": 4,   "scale": 0.60, "color": color.cyan},
    "neptune": {"distance": 26, "speed": 3.5, "scale": 0.58, "color": color.azure},
}

choice = input(
    "Enter a planet name (mercury, venus, earth, mars, jupiter, saturn, uranus, neptune),\n"
    "or type 'all', or just press Enter for all planets: "
).strip().lower()

sun = Planet(
    position=Vec3(0, 0, 0),
    velocity=Vec3(0, 0, 0),
    mass=10000,
    scale=2,
    color_value=color.yellow,
    name="Sun"
)

planets = [sun]

if choice == "" or choice == "all":
    selected_names = list(planet_data.keys())
elif choice in planet_data:
    selected_names = [choice]
else:
    print("Planet not recognized. Showing all planets.")
    selected_names = list(planet_data.keys())

for name in selected_names:
    data = planet_data[name]
    planet = Planet(
        position=Vec3(data["distance"], 0, 0),
        velocity=Vec3(0, 0, data["speed"]),
        mass=10,
        scale=data["scale"],
        color_value=data["color"],
        name=name.capitalize()
    )
    planets.append(planet)

info_text = Text(
    text='Click a planet',
    position=(-0.7, 0.45),
    scale=1.5
)

def input(key):
    if key == 'left mouse down':
        for planet in planets:
            if planet.hovered:
                info_text.text = f"Selected: {planet.name}"
                print(f"You clicked on {planet.name}")

def update():
    for planet in planets:
        if planet == sun:
            continue

        dx = sun.position.x - planet.position.x
        dy = sun.position.y - planet.position.y
        dz = sun.position.z - planet.position.z

        distance = math.sqrt(dx**2 + dy**2 + dz**2)

        if distance == 0:
            continue

        force = G * sun.mass / (distance ** 2)

        ax = force * dx / distance
        ay = force * dy / distance
        az = force * dz / distance

        planet.velocity += Vec3(ax, ay, az) * dt
        planet.position += planet.velocity * dt

EditorCamera()
app.run()