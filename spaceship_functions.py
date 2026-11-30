import math


def launch_ball_spaceship(artificial_gravity_acceleration, initial_velocity, initial_angle, spaceship_radius, visual=False, dt=0.001):
    """
    This simulates one launch of an object in artificial gravity.

    Inputs:
    - Gravitational acceleration (g)
    - Initial velocity (v)
    - Initial angle (theta)
    - Spaceship radius (R)

    Outputs:
    - Distance traveled (d) <measured as straight line distance>
    - Maximum height (h) <measured as distance from floor>
    - Airtime (T)
    - Launch_angle_change (alpha) <measured as angle between final and initial position of launch point>
    - Object_angle_change (beta) <measured as angle between final and initial position of the object>
    """

    #dt = 0.001

    t = 0.0
    x = 0.0
    y = -1 * spaceship_radius

    x_list = [x]
    y_list = [y]
    t_list = [t]

    x_i_list = [x]
    y_i_list = [y]

    beta_i = math.atan2(y, x) + math.pi/2
    r_i = (x**2 + y**2)**0.5

    alpha_list = [0]
    beta_list = [beta_i]
    r_i_list = [r_i]

    v = initial_velocity
    theta = initial_angle
    v_x = v * math.cos(theta) + (artificial_gravity_acceleration * spaceship_radius)**0.5
    v_y = v * math.sin(theta)

    R = spaceship_radius

    alpha = 0.0
    beta = 0.0

    omega = (artificial_gravity_acceleration / R)**0.5
    # There should be zero acceleration

    max_h = 0.0 # Distance from edge of the spaceship
    
    while (x**2 + y**2) <= R**2: # While it hasn't returned to the "floor"
        t += dt
        x += v_x * dt
        y += v_y * dt

        x_list.append(x)
        y_list.append(y)
        t_list.append(t)

        alpha_i = omega * t - math.pi/2
        x_i_list.append(R * math.cos(alpha_i))
        y_i_list.append(R * math.sin(alpha_i))

        beta_i = math.atan2(y, x) + math.pi/2
        r_i = (x**2 + y**2)**0.5

        beta_list.append(beta_i)
        r_i_list.append(r_i)

        alpha_list.append(alpha_i)

        r = (x**2 + y**2)**0.5

        h = R - r
        if h > max_h:
            max_h = h
    
    d = (x**2 + (R + y)**2)**0.5
    alpha = omega * t
    angle = math.asin(d / (2 * (x**2 + y**2)**0.5))
    if angle < 0:
        angle += math.pi
    #beta = 2 * angle

    beta = math.atan2(y, x) + math.pi/2

    #print(x, y)

    if visual == True:
        #print(t_list)
        return x_list, y_list, t_list, x_i_list, y_i_list, beta_list, r_i_list, alpha_list
        
    return d, max_h, t, alpha, beta
