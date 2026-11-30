import random
import math
import numpy as np
import matplotlib.pyplot as plt
import sys

import planetary_functions
import spaceship_functions


"""
Usage:
    python3 monte_carlo.py RUNS MIN_SPEED MAX_SPEED MIN_ANGLE MAX_ANGLE (degrees) MIN_RADIUS MAX_RADIUS ACCELERATION
"""

if len(sys.argv) < 8:
    raise ValueError("""
Usage:
    python3 monte_carlo.py RUNS MIN_SPEED MAX_SPEED MIN_ANGLE MAX_ANGLE (degrees) MIN_RADIUS MAX_RADIUS ACCELERATION
""")



runs = int(sys.argv[1])
min_speed = float(sys.argv[2])
max_speed = float(sys.argv[3])
min_angle = float(sys.argv[4]) * math.pi / 180
min_angle_degree = float(sys.argv[4])
max_angle = float(sys.argv[5]) * math.pi / 180
min_radius = float(sys.argv[6])
max_radius = float(sys.argv[7])
acceleration = float(sys.argv[8])

######
# Storage for each trial
######
store_initial_velocity = []
store_initial_angle = []
store_radius = []

store_planet_distance = []
store_planet_height = []
store_planet_airtime = []

store_spaceship_distance = []
store_spaceship_height = []
store_spaceship_airtime = []
store_spaceship_alpha = []
store_spaceship_beta = []
store_spaceship_arcd = []




#####
# Trials
#####

for trial in range(runs):
    # Setting up variables
    initial_velocity = random.uniform(min_speed, max_speed)
    initial_angle = random.uniform(min_angle, max_angle)
    initial_radius = random.uniform(min_radius, max_radius)

    store_initial_velocity.append(initial_velocity)
    store_initial_angle.append(initial_angle)
    store_radius.append(initial_radius)

    # Planetary simulation
    d, h, T = planetary_functions.launch_ball_planetary(acceleration, initial_velocity, initial_angle)

    store_planet_distance.append(d)
    store_planet_height.append(h)
    store_planet_airtime.append(T)

    # Spaceship simulation
    d, h, T, alpha, beta = spaceship_functions.launch_ball_spaceship(acceleration, initial_velocity, initial_angle, initial_radius)

    store_spaceship_distance.append(d)
    store_spaceship_height.append(h)
    store_spaceship_airtime.append(T)
    store_spaceship_alpha.append(alpha)
    store_spaceship_beta.append(beta)
    store_spaceship_arcd.append(beta * initial_radius - alpha * initial_radius)





#####
# Data processing and visualization
#####

fig, [[ad, ah, at], [dd, dh, dt], [pd, ph, pt]] = plt.subplots(3, 3, subplot_kw={'projection': '3d'})

for item in [ad, ah, at, dd, dh, dt, pd, ph, pt]:
    item.set_xlabel("Station Radius")
    item.set_ylabel("Launch Velocity")
    if item in [ad, dd, pd]:
        item.view_init()
    else:
        item.view_init(elev=30, azim=120)

plt.suptitle(f"Projectile Trajectory, speed={min_speed}, angle={min_angle_degree}", size="x-large")

ad.set_title("Distance traveled by object")
ah.set_title("Maximum height of object")
at.set_title("Airtime")

ad.set_zlabel("Distance")
ah.set_zlabel("Height")
at.set_zlabel("Time")

dd.set_title("Difference in distance traveled, absolute difference of spaceship trajectory")
dh.set_title("Difference in maximum height, absolute difference of spaceship trajectory")
dt.set_title("Difference in airtime, absolute difference of spaceship trajectory")

dd.set_zlabel("Distance")
dh.set_zlabel("Height")
dt.set_zlabel("Time")

pd.set_title("Fractional difference in distance traveled, spaceship deviation")
ph.set_title("Fractional difference in maximum height, spaceship deviation")
pt.set_title("Fractional difference in airtime, spaceship deviation")

pd.set_zlabel("Distance")
ph.set_zlabel("Height")
pt.set_zlabel("Time")

dot_alpha = 0.5

# Pure data
ad.scatter(store_radius, store_initial_velocity, store_planet_distance, color="green", label="Planetary", marker=".", alpha=dot_alpha)
ad.scatter(store_radius, store_initial_velocity, store_spaceship_arcd, color="blue", label="Spaceship", marker=".", alpha=dot_alpha)

ah.scatter(store_radius, store_initial_velocity, store_planet_height, color="green", label="Planetary", marker=".", alpha=dot_alpha)
ah.scatter(store_radius, store_initial_velocity, store_spaceship_height, color="blue", label="Spaceship", marker=".", alpha=dot_alpha)

at.scatter(store_radius, store_initial_velocity, store_planet_airtime, color="green", label="Planetary", marker=".", alpha=dot_alpha)
at.scatter(store_radius, store_initial_velocity, store_spaceship_airtime, color="blue", label="Spaceship", marker=".", alpha=dot_alpha)

# Processed data

# Processing height
store_difference_distance = []
store_difference_height = []
store_difference_airtime = []

store_percent_distance = []
store_percent_height = []
store_percent_airtime = []

for trial in range(len(store_spaceship_height)):
    delta_h = store_spaceship_height[trial] - store_planet_height[trial]
    store_difference_height.append(delta_h)

    store_percent_height.append(delta_h / store_planet_height[trial])
    
    delta_d = store_spaceship_arcd[trial] - store_planet_distance[trial]
    store_difference_distance.append(delta_d)

    store_percent_distance.append(delta_d / store_planet_distance[trial])

    delta_t = store_spaceship_airtime[trial] - store_planet_airtime[trial]
    store_difference_airtime.append(delta_t)

    store_percent_airtime.append(delta_t / store_planet_airtime[trial])


dd.scatter(store_radius, store_initial_velocity, store_difference_distance, color="black", label="delta", marker=".", alpha=dot_alpha)

dh.scatter(store_radius, store_initial_velocity, store_difference_height, color="black", label="delta", marker=".", alpha=dot_alpha)

dt.scatter(store_radius, store_initial_velocity, store_difference_airtime, color="black", label="delta", marker=".", alpha=dot_alpha)

pd.scatter(store_radius, store_initial_velocity, store_percent_distance, color="black", label="delta", marker=".", alpha=dot_alpha)

ph.scatter(store_radius, store_initial_velocity, store_percent_height, color="black", label="delta", marker=".", alpha=dot_alpha)

pt.scatter(store_radius, store_initial_velocity, store_percent_airtime, color="black", label="delta", marker=".", alpha=dot_alpha)




at.legend()
dt.legend()
pt.legend()

plt.show()

