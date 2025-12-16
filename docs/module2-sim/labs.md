# Module 2 Labs & Assignments

This document contains the consolidated labs and assignments for the second module, "Digital Twin (Gazebo + Unity)".

## Week 4 Lab: Spawning a Simple Robot in Gazebo

**Objective**: Create a simple robot model and spawn it in Gazebo.

**Instructions**:

1.  Create a new ROS 2 package for your Gazebo projects.
2.  Inside your package, create a `models` directory to hold your robot model.
3.  Create a new directory for your robot (e.g., `my_robot`).
4.  Inside the `my_robot` directory, create a `model.sdf` file that defines a simple chassis for your robot (a box is a good start).
5.  Create a `model.config` file to give your robot a name and description.
6.  Set the `GAZEBO_MODEL_PATH` environment variable to include your new `models` directory.
7.  Launch Gazebo.
8.  Find your robot in the "Insert" tab and add it to the world.

### Week 4 Assignment

1.  Modify your robot's SDF file to add wheels. You will need to create new `<link>` elements for the wheels and connect them to the chassis with `<joint>` elements.
2.  Create a new model for a different object, such as a cylinder or a sphere.
3.  Create a Gazebo world file (`.world`) that includes your robot and the other objects you created. You can do this by saving the world from the Gazebo GUI.

---

## Week 5 Lab: Controlling a Robot with ROS 2

**Objective**: Control a simulated robot in Gazebo using ROS 2 topics.

**Instructions**:

1.  Add the `gazebo_ros_diff_drive` plugin to your robot's SDF file. This will allow you to control it with `geometry_msgs/Twist` messages.
2.  Configure the plugin with the correct joint names for your robot's wheels.
3.  Create a ROS 2 launch file that starts Gazebo and spawns your robot.
4.  Launch your simulation using `ros2 launch`.
5.  Use `ros2 topic pub` to send a `Twist` message to the `/cmd_vel` topic and make your robot move.

### Week 5 Assignment

1.  Add a camera sensor to your robot's SDF file using the `gazebo_ros_camera` plugin.
2.  Use `ros2 topic echo` to inspect the image data being published by the simulated camera.
3.  Write a simple ROS 2 Python node that subscribes to the camera topic and uses OpenCV to display the image.

---

## Week 6 Lab: Your First Unity Robotics Project

**Objective**: Set up a Unity project for robotics simulation and connect it to ROS 2.

**Instructions**:

1.  Install a recommended version of Unity and create a new 3D project.
2.  Install the Unity Robotics Hub packages.
3.  Import a URDF model of a robot (e.g., TurtleBot3) into your Unity scene.
4.  Configure the `ROSConnection` component to connect to your ROS 2 network.
5.  Create a C# script that publishes the robot's position to a ROS 2 topic.
6.  Run the Unity simulation and verify that the position data is being published using `ros2 topic echo`.

### Week 6 Assignment

1.  Create a ROS 2 Python node that subscribes to the position topic from Unity and prints the received data.
2.  Explore the Unity Asset Store and import a 3D environment model into your scene.
3.  (Challenge) Try to control the robot in Unity by creating a ROS 2 node that publishes `Twist` messages and a C# script in Unity that subscribes to this topic and moves the robot.
