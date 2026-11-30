#!/bin/bash

angles="30 45 60 90 120 135 150"

velocities="10 20 30"

radii="100 1000 10000"

for angle in $angles; do
	for velocity in $velocities; do
		for radius in $radii; do
			echo python3 visual.py $angle $velocity $radius
		done
	done
done
