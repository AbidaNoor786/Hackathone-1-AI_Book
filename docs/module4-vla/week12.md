---
sidebar_position: 12
---

# Week 12: Capstone Project: Autonomous Humanoid - Part 2

Last week, we set up the simulation environment for our capstone project. This week, we will focus on **perception and control**. We will create the systems that allow our robot to "see" the world and move its arm to interact with it.

## Perception System

The goal of our perception system is to identify the objects on the table and determine their position. We will use a simple color-based object detection approach.

### The Perception Pipeline

1.  **Get Camera Data**: We will use the ROS 2 bridge in Isaac Sim to publish images from the robot's camera to a ROS 2 topic.
2.  **Color Thresholding**: We will create a ROS 2 node that subscribes to the camera topic and performs color thresholding to isolate the objects of interest based on their color.
3.  **Find Contours**: After thresholding, we will use OpenCV to find the contours of the objects.
4.  **Calculate Centroids**: For each contour, we will calculate the centroid, which will give us the 2D position of the object in the image.
5.  **Publish Object Positions**: Our perception node will publish the 2D positions of the detected objects to a new ROS 2 topic.

## Control System

The control system will be responsible for moving the robot's arm to a target position. We will use a simple inverse kinematics (IK) solver to calculate the joint angles required to reach a target pose.

### The Control Pipeline

1.  **Subscribe to Target Pose**: We will create a ROS 2 node that subscribes to a topic where the target pose for the end-effector will be published.
2.  **Inverse Kinematics**: When a target pose is received, the node will use an IK solver to calculate the required joint angles for the robot's arm.
3.  **Publish Joint Commands**: The control node will publish the calculated joint angles to the ROS 2 topics that control the robot's arm joints in Isaac Sim.

## Lab: Implementing Perception and Control

In this week's lab, we will implement the perception and control systems for our robot.

### Lab Steps

1.  **Create the Perception Node**:
    -   Create a new ROS 2 Python package for your capstone project.
    -   Create a node that subscribes to the image topic from Isaac Sim.
    -   Implement the color thresholding and contour finding logic using OpenCV.
    -   Publish the centroids of the detected objects to a new topic.

2.  **Create the Control Node**:
    -   Create a node that will control the robot's arm.
    -   For now, you can have it subscribe to a "dummy" topic where you will manually publish a target pose.
    -   Isaac Sim has a built-in IK solver that you can use. You will need to create a ROS 2 service or action to call it.
    -   The node should publish the joint angles to the appropriate topics to control the arm in Isaac Sim.

3.  **Test the Systems**:
    -   Run your perception node and verify that it can detect the objects on the table.
    -   Run your control node and manually publish target poses to see if the robot's arm moves as expected.

## Assignment

1.  Improve the perception system. Can you make it more robust to changes in lighting? Can you detect multiple objects of different colors?
2.  Implement a simple "brain" node that connects the perception and control systems. This node will subscribe to the object positions from the perception node and (for now) automatically choose the first object as the target. It will then publish the target pose to the control node.
3.  (Challenge) Instead of just using the 2D position from the camera, try to get the 3D position of the objects. You will need to use the depth camera in Isaac Sim and some camera geometry to project the 2D pixel coordinates into 3D space.

We are making great progress on our capstone project! Next week, in our final lesson, we will put everything together, add a simple language interface, and have our autonomous humanoid robot perform its task.