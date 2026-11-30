import math
import numpy
import pygame
import imageio.v2 as imageio
import sys

import planetary_functions
import spaceship_functions

pygame.font.init()
#print(pygame.font.get_fonts())
#my_font = pygame.font.SysFont("iosevkatermnerdfontmono", 20, bold=True)
my_font = pygame.font.SysFont("arial", 20, bold=True)

####
# Parameters
####

if len(sys.argv) < 3:
    raise ValueError("Usage: python3 visual.py VELOCITY ANGLE RADIUS")

g = 9.81
v_i = float(sys.argv[1])
angle_i_d = float(sys.argv[2])
angle_i = angle_i_d * math.pi/180

R = float(sys.argv[3])



####
# Colors
####

black = (29, 32, 33)
white = (235, 219, 178)
green = (184, 187, 38)
blue = (69, 133, 136)
yellow = (254, 128, 25)
gray = (102, 92, 84)



def draw_to_canvas(proj_x, proj_y, proj_max_length, proj_max_height, proj_s_x, proj_s_y, s_x_i, s_y_i, R, data):
    
    proj_max_length *= 1.5

    proj_max_length = abs(proj_max_length)

    if proj_max_length < 1:
        proj_max_length = 20

    surface = pygame.Surface((1920, 1080))

    surface.fill(black)

    # Planet
    # Planet surface
    pygame.draw.polygon(surface, gray, [(80, 1040), (880, 1040), (880, 1000), (80, 1000)])

    # Ball
    ball_x = 480 + proj_x / proj_max_length * 400
    ball_y = 1000 - proj_y / proj_max_length * 400

    pygame.draw.circle(surface, green, (ball_x, ball_y), 10)

    # Thrower
    ball_x = 480
    ball_y = 1000

    pygame.draw.circle(surface, yellow, (ball_x, ball_y), 10)


    # Spaceship
    # Spaceship surface
    pygame.draw.circle(surface, gray, (1440, 540), 410, 10)

    # Ball
    ball_x = 1440 + proj_s_x / R * 400
    ball_y = 540 - proj_s_y / R * 400

    pygame.draw.circle(surface, blue, (ball_x, ball_y), 10)

    # Thrower
    ball_x = 1440 + s_x_i / R * 400
    ball_y = 540 - s_y_i / R * 400

    pygame.draw.circle(surface, yellow, (ball_x, ball_y), 10)


    # Additional text details
    parameter = my_font.render(f"Gravitational Acceleration: {g:.2f}m/s^2", True, white)
    surface.blit(parameter, (0, 0))
    parameter = my_font.render(f"Initial Velocity: {v_i}m/s", True, white)
    surface.blit(parameter, (0, 25))
    parameter = my_font.render(f"Launch Angle: {angle_i_d} degrees", True, white)
    surface.blit(parameter, (0, 50))
    parameter = my_font.render(f"Spaceship Radius: {R}m", True, white)
    surface.blit(parameter, (0, 75))

    result = my_font.render(f"Planet / Spaceship Distance: {data[0]:.2f}m / {data[3]:.2f}m", True, white)
    surface.blit(result, (0, 120))
    result = my_font.render(f"Planet / Spaceship Max Height: {data[1]:.2f}m / {data[4]:.2f}m", True, white)
    surface.blit(result, (0, 145))
    result = my_font.render(f"Planet / Spaceship Airtime: {data[2]:.2f}s / {data[5]:.2f}s", True, white)
    surface.blit(result, (0, 170))

    credit = my_font.render("Sophia Liu, Vicky Courtright-Lim, Acchs Zhou | Using Python to Model Rotational Artificial Gravity on a Spaceship | Matter and Interactions I (2026)", True, white)
    surface.blit(credit, (0,1050))

    description = my_font.render("Planetary Gravity", False, white)
    surface.blit(description, (120, 600))

    description = my_font.render("Artificial Gravity", False, white)
    surface.blit(description, (1080, 600))

    return pygame.surfarray.array3d(surface).swapaxes(0, 1)
    #return surface



def draw_comparison(proj_x, proj_y, proj_s_x, proj_s_y, max_length, data):

    surface = pygame.Surface((1920, 1080))
    
    surface.fill(black)

    # Surface
    pygame.draw.polygon(surface, gray, [(80, 1040), (1840, 1040), (1840, 1000), (80, 1000)])

    # Thrower
    ball_x = 960
    ball_y = 1000

    pygame.draw.circle(surface, yellow, (ball_x, ball_y), 10)

    # Planet Ball
    ball_x = 960 + proj_x / max_length * 800
    ball_y = 1000 - proj_y / max_length * 800

    pygame.draw.circle(surface, green, (ball_x, ball_y), 10)

    # Spaceship Ball
    ball_x = 960 + proj_s_x / max_length * 800
    ball_y = 1000 - proj_s_y / max_length * 800

    pygame.draw.circle(surface, blue, (ball_x, ball_y), 10)

    # Additional text details
    parameter = my_font.render(f"Gravitational Acceleration: {g:.2f}m/s^2", True, white)
    surface.blit(parameter, (0, 0))
    parameter = my_font.render(f"Initial Velocity: {v_i}m/s", True, white)
    surface.blit(parameter, (0, 25))
    parameter = my_font.render(f"Launch Angle: {angle_i_d} degrees", True, white)
    surface.blit(parameter, (0, 50))
    parameter = my_font.render(f"Spaceship Radius: {R}m", True, white)
    surface.blit(parameter, (0, 75))

    result = my_font.render(f"Planet / Spaceship Distance: {data[0]:.2f}m / {data[3]:.2f}m", True, white)
    surface.blit(result, (0, 120))
    result = my_font.render(f"Planet / Spaceship Max Height: {data[1]:.2f}m / {data[4]:.2f}m", True, white)
    surface.blit(result, (0, 145))
    result = my_font.render(f"Planet / Spaceship Airtime: {data[2]:.2f}s / {data[5]:.2f}s", True, white)
    surface.blit(result, (0, 170))

    credit = my_font.render("Sophia Liu, Vicky Courtright-Lim, Acchs Zhou | Using Python to Model Rotational Artificial Gravity on a Spaceship | Matter and Interactions I (2026)", True, white)
    surface.blit(credit, (0,1050))

    description = my_font.render("Comparison", False, white)
    surface.blit(description, (200, 300))

    return pygame.surfarray.array3d(surface).swapaxes(0, 1)
    



visual = True
dt = 0.01

p_x, p_y, p_t = planetary_functions.launch_ball_planetary(g, v_i, angle_i, visual, dt)

max_length, max_height, airtime = planetary_functions.launch_ball_planetary(g, v_i, angle_i, False, dt)
 

s_x, s_y, s_t, s_x_i, s_y_i, s_beta, s_r, s_alpha = spaceship_functions.launch_ball_spaceship(g, v_i, angle_i, R, visual, dt)

spaceship_length, spaceship_height, spaceship_airtime, alpha, beta = spaceship_functions.launch_ball_spaceship(g, v_i, angle_i, R, False, dt)

arcd = R * (beta - alpha)



if len(s_t) > len(p_t):
    longest = len(s_t)
else:
    longest = len(p_t)

for item in [p_x, p_y, p_t, s_x, s_y, s_t, s_x_i, s_y_i]:
    pass

s_arcd = []
s_h = []

for i in range(len(s_alpha)):
    l_arcd = (s_beta[i] - s_alpha[i] - math.pi/2) * R

    l_h = R - s_r[i]

    s_arcd.append(l_arcd)

    s_h.append(l_h)

max_l = max(abs(max_length), abs(arcd))

frames = []
frames2 = []

data = [max_length, max_height, airtime, arcd, spaceship_height, spaceship_airtime]

print("Rendering")

for i in range(longest):

    i_p = i
    i_s = i

    if i >= len(s_t):
        i_s = -1
        
    if i >= len(p_t):
        i_p = -1

    frame = draw_to_canvas(p_x[i_p], p_y[i_p], max_length, max_height, s_x[i_s], s_y[i_s], s_x_i[i_s], s_y_i[i_s], R, data)

    
    frame2 = draw_comparison(p_x[i_p], p_y[i_p], s_arcd[i_s], s_h[i_s], max_l, data)

    frames.append(frame)
    frames2.append(frame2)



print("Encoding")
FPS = int(1 / dt)
writer = imageio.get_writer(f"{v_i}_{angle_i_d}_{R}.mp4", fps=FPS, codec='libx264', quality=8)

for frame in frames:
    writer.append_data(frame)

for i in range(1 * FPS):
    writer.append_data(frames[-1])

for frame in frames2:
    writer.append_data(frame)

for i in range(1 * FPS):
    writer.append_data(frames2[-1])

writer.close()


