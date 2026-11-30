# 33151-project

Authors: 
- Vicky Courtright-Lim
- Sophia Liu
- Acchs Zhou

## Check out the video!
[![Simulation Renders]](https://acchs.me/candle/CMUPublic/33-151_Simulation_Video.mp4)

## How do I run it?

1. Installing dependencies
You're going to need Python installed on your system. If you have pip, run
`pip install -r requirements`
Note: You can install the Iosevka font pack and change the settings in visual.py

2. Running the program
Each program can be run separately

Primary:
`./launch.sh`
Beware: it takes a long time and renders a lot of videos

Monte Carlo:
`python3 monte_carlo.py RUNS MIN_SPEED MAX_SPEED MIN_ANGLE MAX_ANGLE (degrees) MIN_RADIUS MAX_RADIUS ACCELERATION`

Visual:
`python3 visual.py VELOCITY ANGLE RADIUS`
