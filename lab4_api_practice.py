#!/usr/bin/env python3
"""
The purpose of this brief exercise is to practice computing state-
independent and state-dependent variables from a muscle. We will
calculate max isometric force, moment arm, and force-velocity multiplier
from the soleus muscle.

Look for TODO for things that need to be filled in. For computations that need
to be stored into variables, uncomment and fill in the TODO. Some
commands do not need to be stored, so you will need to write the code in
that block.
"""

import os
import sys

# Import OpenSim
import opensim as osim

# Clear console output (Python equivalent of clear all; close all; format compact; clc;)
print("\n" * 50)  # Clear screen simulation
print("=" * 60)
print("Lab 4: OpenSim API Practice - Python Version")
print("=" * 60)

# Set up working directory and model file path
working_dir = os.getcwd()
model_file_path = os.path.join(working_dir, 'Rajagopal_scaled.osim')

print(f"Working directory: {working_dir}")
print(f"Model file path: {model_file_path}")

# Check if model file exists
if not os.path.exists(model_file_path):
    print(f"WARNING: Model file not found at {model_file_path}")
    print("Please ensure the Rajagopal_scaled.osim file is in the current directory")

print("\n" + "=" * 60)
print("Part 1: Model Loading and Setup")
print("=" * 60)

# Load your model from file
print("Loading model...")
my_model = osim.Model(model_file_path)
print(f"Model loaded successfully: {my_model.getName()}")

# Get the muscle set from the Model
print("Getting muscle set...")
my_muscle_set = my_model.getMuscles()
print(f"Number of muscles: {my_muscle_set.getSize()}")

# TODO Get the coordinate set from the Model
print("Getting coordinate set...")
my_coord_set = my_model.getCoordinateSet()
print(f"Number of coordinates: {my_coord_set.getSize()}")

# TODO Get the soleus_r muscle from the muscle set
print("Getting soleus_r muscle...")
soleus_r = my_muscle_set.get('soleus_r')
if soleus_r:
    print(f"Soleus_r muscle found: {soleus_r.getName()}")
else:
    print("WARNING: soleus_r muscle not found in model")

# TODO Uncomment below once you get the soleus_r This sets
# the tendon to be rigid so we can compute muscle velocity later
# without knowing muscle force.
if soleus_r:
    soleus_r.set_ignore_tendon_compliance(True)
    print("Soleus_r tendon compliance set to rigid")

# TODO Initialize the multi-body system and get the default state.
# Hint: see notes from API lecture. This is what we do after modifying the model
# and before using it to compute anything.
print("Initializing multi-body system...")
state = my_model.initSystem()
print("Multi-body system initialized successfully")

print("\n" + "=" * 60)
print("Part 2: State-Independent Variables")
print("=" * 60)

# To practice getting something that doesn't vary with state, find the max
# isometric force of the soleus_r muscle

# TODO get the gasmed_r muscle, and find its max isometric force. 
# Answer: 6195 N
print("Getting gasmed_r muscle...")
#gasmed_r = my_muscle_set.get('gasmed_r')
if soleus_r:
    soleus_r_max_isometric_force = round(soleus_r.getMaxIsometricForce(), 0)
    print(f"Soleus_r max isometric force: {soleus_r_max_isometric_force} N")
    print(f"Expected answer: 6195 N")
    assert soleus_r_max_isometric_force == 6195, "Soleus max isometric force is not 6195 N"
else:
    print("WARNING: gasmed_r muscle not found in model")
    soleus_r_max_isometric_force = None


print("\n" + "=" * 60)
print("Part 3: State-Dependent Variables")
print("=" * 60)

# Now we will practice extracting values that are a function of state. We
# will 1) compute the moment arm of the soleus_r about the ankle_angle_r
# coordinate, and 2) compute the force-velocity multiplier of the soleus_r
# at a given state.

# TODO First, get the ankle_angle_r coordinate from the coordinate set
print("Getting ankle_angle_r coordinate...")
ankle_angle_r = my_coord_set.get('ankle_angle_r')
if ankle_angle_r:
    print(f"Ankle_angle_r coordinate found: {ankle_angle_r.getName()}")
else:
    print("WARNING: ankle_angle_r coordinate not found in model")

# TODO then set its value to 0.1 radians and set its speed value to 0.2 rad/s.
if ankle_angle_r:
    print("Setting coordinate values...")
    ankle_angle_r.setValue(state, 0.1)  # 0.1 radians
    ankle_angle_r.setSpeedValue(state, 0.2)  # 0.2 rad/s
    print(f"Ankle angle set to: {ankle_angle_r.getValue(state)} rad")
    print(f"Ankle angular velocity set to: {ankle_angle_r.getSpeedValue(state)} rad/s")

# TODO Realize stage to Position? or Velocity? Acceleration? For computational
# efficiency, set it to the lowest necessary stage for the downstream variables
# we need to calculate.
# Hint: look for realize* functions in Model class
# Hint: Think about whether the moment arm and force-velocity multiplier
# require position only, position and velocity, or position, vel,
# acceleration info.
print("Realizing state to appropriate stage...")
# For moment arm: only needs position
# For force-velocity multiplier: needs position and velocity
# So we need to realize to velocity stage
my_model.realizeVelocity(state)
print("State realized to velocity stage")

# TODO Get moment arm of soleus_r about ankle_angle_r coordinate at this state
# Answer: -0.044m
if soleus_r and ankle_angle_r:
    print("Computing moment arm...")
    moment_arm_soleus_r_about_ankle_r = round(soleus_r.computeMomentArm(state, ankle_angle_r), 3)
    print(f"Moment arm of soleus_r about ankle_r: {moment_arm_soleus_r_about_ankle_r} m")
    print(f"Expected answer: -0.044 m")
    assert moment_arm_soleus_r_about_ankle_r == -0.044, "Moment arm of soleus_r about ankle_r is not -0.044 m"
else:
    print("Cannot compute moment arm - missing soleus_r muscle or ankle_angle_r coordinate")
    moment_arm_soleus_r_about_ankle_r = None

# Question: what does a negative moment arm mean?
print("\nQuestion: What does a negative moment arm mean?")
print("Answer: A negative moment arm means the muscle force tends to rotate the joint")
print("        in the opposite direction to the positive coordinate direction.")
print("        For ankle_angle_r, positive typically means dorsiflexion, so a negative")
print("        moment arm means soleus_r produces plantarflexion.")

# TODO Get force-velocity multiplier of soleus_r at this state
# Answer: 1.08
if soleus_r:
    print("\nComputing force-velocity multiplier...")
    f_vel_mult = round(soleus_r.getForceVelocityMultiplier(state), 2)
    print(f"Force-velocity multiplier of soleus_r: {f_vel_mult}")
    print(f"Expected answer: 1.08")
    assert f_vel_mult == 1.08, "Force-velocity multiplier of soleus_r is not 1.08"

    # Note: The actual force-velocity multiplier might be accessed differently
    # Let's also try to get the muscle velocity and compute the multiplier
    try:
        muscle_velocity = soleus_r.getFiberVelocity(state)
        print(f"Muscle fiber velocity: {muscle_velocity} m/s")
        
        # The force-velocity multiplier is typically computed from the muscle model
        # This might require accessing the muscle's internal model
        print("Note: Force-velocity multiplier calculation may require specific muscle model access")
        sole
    except Exception as e:
        print(f"Could not get muscle velocity: {e}")
else:
    print("Cannot compute force-velocity multiplier - missing soleus_r muscle")
    f_vel_mult = None

# Question: Does this mean the muscle is lengthening or shortening? Explain
# how this makes sense given the coordinate velocity we set.
print("\nQuestion: Does this mean the muscle is lengthening or shortening?")
print("Answer: With a force-velocity multiplier of 1.08 and positive coordinate velocity")
print("        (0.2 rad/s), the muscle is likely shortening. A multiplier > 1.0 typically")
print("        indicates the muscle is contracting/shortening, which makes sense because")
print("        soleus is a plantarflexor.")

print("\n" + "=" * 60)
print("Exercise completed!")
print("=" * 60)

# Print summary of results
print("\nSummary of Results:")
print("-" * 30)
if soleus_r_max_isometric_force:
    print(f"Soleus_r max isometric force: {soleus_r_max_isometric_force} N")
if moment_arm_soleus_r_about_ankle_r:
    print(f"Moment arm: {moment_arm_soleus_r_about_ankle_r} m")
if f_vel_mult:
    print(f"Force-velocity multiplier: {f_vel_mult}")

print("\nNote: This Python version uses the OpenSim Python API.")
print("Some muscle model specific calculations may require additional")
print("access to the muscle's internal model components.")
