---
sidebar_position: 11
---

# Week 11: Capstone Project: Autonomous Humanoid - Part 1

Welcome to the capstone project! Over the next three weeks, we will bring together everything we have learned in this course to build a simulated autonomous humanoid robot. Our robot will be able to perceive its environment, understand simple commands, and perform basic tasks.

This week, we will focus on the first part of the project: **setting up the simulation environment and the robot model**.

## Project Overview

Our goal is to create a simulation in NVIDIA Isaac Sim where a humanoid robot can perform a simple task based on a language command. The task will be to pick up an object of a specific color from a table.

To achieve this, we will need to:
1.  Set up a scene in Isaac Sim with a humanoid robot and a table with objects.
2.  Integrate the robot with ROS 2.
3.  Create a perception system that can identify the objects on the table.
4.  Create a control system that can move the robot's arm to a target position.
5.  Create a simple "brain" that orchestrates the perception and control systems based on a language command.

## The Robot Model

For this project, we will be using the **JetBot** from the NVIDIA Jetson ecosystem as our base, but we will be adding a humanoid upper body and arms. This will give us a good balance of a stable mobile base and a capable manipulator. Isaac Sim has a pre-built JetBot model that we can use as a starting point.

## Lab: Setting up the Scene

In this lab, we will create the simulation environment for our capstone project.

### Lab Steps

1.  **Create a New Scene**:
    -   Start Isaac Sim and create a new, empty scene.

2.  **Add a Ground Plane and a Table**:
    -   Add a ground plane for the robot to move on.
    -   Add a table to the scene. You can find a table model in the Isaac Sim content browser or create a simple one using basic shapes.

3.  **Add Objects to the Table**:
    -   Create several simple objects (e.g., cubes, spheres) of different colors and place them on the table.

4.  **Import the Humanoid Robot**:
    -   We will use a pre-made humanoid robot model for this project. You can find one in the Isaac Sim content browser or download one from an online source.
    -   Import the robot into the scene and position it in front of the table.

5.  **Configure the Robot's Physics**:
    -   Ensure that the robot has the correct physics properties (e.g., mass, collision shapes) so that it interacts realistically with the environment.

## Assignment

1.  Customize the simulation environment. Add more objects to the scene to make it more interesting and challenging.
2.  Experiment with different humanoid robot models. See if you can find one that has a gripper that you can control.
3.  Write a simple Python script in Isaac Sim to programmatically change the color of the objects on the table. This will be useful for creating a more diverse training environment later on.

This week, we have set the stage for our capstone project. We have a simulation environment, a robot, and a task. Next week, we will focus on the perception and control systems for our robot.