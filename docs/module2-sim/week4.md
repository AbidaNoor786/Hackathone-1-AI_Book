---
sidebar_position: 4
---

# Week 4: Introduction to Gazebo

Welcome to Module 2! In this module, we will explore the world of robotics simulation. Simulation is a critical tool in robotics, allowing us to test our code and algorithms in a safe, controlled, and repeatable environment before deploying them on a physical robot. Our first simulator of choice is **Gazebo**.

## What is Gazebo?

Gazebo is a powerful, open-source 3D robotics simulator. With Gazebo, you can create a virtual world populated with robots, sensors, and objects. It provides a realistic physics engine, high-quality graphics, and convenient programmatic and graphical interfaces.

![Gazebo](https://gazebosim.org/assets/images/gazebo_splash-a7901777d2d3a3f5a164b38d172e9154.png)

### Why Use Gazebo?

- **Realistic Physics**: Gazebo uses the ODE physics engine by default, which allows for high-fidelity simulation of forces, torques, and collisions.
- **Sensor Simulation**: It can simulate a wide variety of sensors, including cameras, laser scanners (LiDAR), IMUs, and more.
- **ROS Integration**: Gazebo is tightly integrated with ROS, making it a natural choice for ROS-based robotics development.

## The Gazebo Interface

When you launch Gazebo, you are presented with a graphical user interface (GUI) that allows you to interact with the simulated world.

- **The World**: The main part of the screen shows the 3D world. You can navigate this world using your mouse.
- **The Scene Panel**: On the left, you can see a hierarchical view of all the models in the world.
- **The Toolbar**: At the top, you have tools to manipulate objects, insert new models, and control the simulation.

## Models in Gazebo

Everything in a Gazebo world is a **model**. A model is a collection of links, joints, collision objects, and visuals. Models are defined using the **Simulation Description Format (SDF)**.

### SDF Files

SDF is an XML-based format that describes everything about a simulation, from the world to the robots to the sensors.

Here is a snippet of an SDF file for a simple box:
```xml
<sdf version='1.7'>
  <model name='my_box'>
    <pose>0 0 0.5 0 0 0</pose>
    <link name='link'>
      <collision name='collision'>
        <geometry>
          <box>
            <size>1 1 1</size>
          </box>
        </geometry>
      </collision>
      <visual name='visual'>
        <geometry>
          <box>
            <size>1 1 1</size>
          </box>
        </geometry>
      </visual>
    </link>
  </model>
</sdf>
```

## Lab: Spawning a Simple Robot

In this lab, we will create a simple mobile robot model and spawn it in Gazebo.

### Lab Steps

1.  **Create a new package**:
    ```bash
    cd ~/ros2_ws/src
    ros2 pkg create --build-type ament_python my_gazebo_pkg
    ```
2.  **Create a `models` directory**:
    ```bash
    mkdir -p my_gazebo_pkg/models/my_robot
    ```
3.  **Create `model.sdf`**:
    Create a file named `model.sdf` in `my_gazebo_pkg/models/my_robot/` with the following content:
    ```xml
    <sdf version='1.7'>
      <model name='my_robot'>
        <link name='chassis'>
          <pose>0 0 0.1 0 0 0</pose>
          <inertial>
            <mass>1.0</mass>
          </inertial>
          <collision name='collision'>
            <geometry>
              <box><size>0.4 0.2 0.1</size></box>
            </geometry>
          </collision>
          <visual name='visual'>
            <geometry>
              <box><size>0.4 0.2 0.1</size></box>
            </geometry>
          </visual>
        </link>
      </model>
    </sdf>
    ```
4. **Create `model.config`**:
   Create a file named `model.config` in `my_gazebo_pkg/models/my_robot/` with the following content:
    ```xml
    <?xml version="1.0"?>
    <model>
      <name>My Robot</name>
      <version>1.0</version>
      <sdf version="1.7">model.sdf</sdf>
      <author>
        <name>Your Name</name>
        <email>your@email.com</email>
      </author>
      <description>
        A simple mobile robot.
      </description>
    </model>
    ```
5.  **Set the Gazebo model path**:
    ```bash
    export GAZEBO_MODEL_PATH=$GAZEBO_MODEL_PATH:~/ros2_ws/src/my_gazebo_pkg/models
    ```
6.  **Launch Gazebo and spawn the robot**:
    ```bash
    gazebo
    ```
    Once Gazebo is open, you can find "My Robot" in the "Insert" tab on the left and drag it into the world.

## Assignment

- Modify the robot's SDF to add wheels.
- Create a new model for a different object (e.g., a cylinder, a sphere).
- Create a world file that includes your robot and the other objects you created.

This week, you've taken your first steps into the world of robotics simulation with Gazebo. Next week, we'll see how to connect our ROS 2 nodes to a simulated robot in Gazebo.