# 33151-project

Authors: 
- Vicky Courtright-Lim
- Sophia Liu
- Acchs Zhou ( acchara3@gmail.com )

## Check out the video!
[Simulation Renders](https://acchs.me/candle/CMUPublic/33-151_Simulation_Video.mp4)

## What is this project?

This is our final project for Carnegie Mellon University's 33-151: Matter & Interactions I, the honors physics course for science majors. In this project, we simulated various mechanical motions within an rotational artificial gravity environment and compared the motion to a planetary gravity environment. The results demonstrated that as spaceship radius increases, the motion deviates less from a planetary environment. Furthermore, if the period or duration of the motion is much smaller than the rotational period of the spaceship, then the motion also deviates insignificantly from that within a planetary environment.

## How do I run it?

1. Installing dependencies
You're going to need Python installed on your system. If you have pip, run
`pip install -r requirements`
Note: You can install the Iosevka font pack and change the settings in visual.py

2. Running the program
Each program can be run separately

Visualizing multiple runs:
`./launch.sh`
Beware: it takes a long time and renders a lot of videos

Monte Carlo:
`python3 monte_carlo.py RUNS MIN_SPEED MAX_SPEED MIN_ANGLE MAX_ANGLE (degrees) MIN_RADIUS MAX_RADIUS ACCELERATION`

Visual:
`python3 visual.py VELOCITY ANGLE RADIUS`
