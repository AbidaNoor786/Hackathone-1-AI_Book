---
sidebar_position: 1
---

# Week 1: Introduction to ROS 2

Welcome to the first week of our journey into the world of robotics! This week, we will be diving into the Robot Operating System (ROS), specifically ROS 2. ROS is the de facto standard for robotics software development, and by the end of this module, you will have a solid foundation to build upon.

## What is ROS?

ROS is an open-source, flexible framework for writing robot software. It is a collection of tools, libraries, and conventions that aim to simplify the task of creating complex and robust robot behavior across a wide variety of robotic platforms.

### The ROS 2 Philosophy

ROS 2 is a complete redesign of ROS 1, built to address the needs of modern robotics applications, including:

- **Multi-robot systems**: ROS 2 is designed for communication between multiple robots.
- **Real-time control**: It has built-in support for real-time systems.
- **Unreliable networks**: ROS 2 is more robust to network dropouts.
- **Production environments**: It is designed to be used in commercial products, not just research.

## Core ROS 2 Concepts

At its core, ROS 2 is all about communication between different parts of a robot's software system. These parts are called **nodes**.

### Nodes

A node is an executable that uses ROS 2 to communicate with other nodes. You can think of a node as a small, single-purpose program. For example, you might have one node for controlling the robot's wheels, another for reading data from a laser scanner, and a third for planning a path for the robot to follow.

### The ROS 2 Graph

The collection of all the nodes in a system and their communication pathways is called the **ROS 2 graph**.

![ROS 2 Graph](https://docs.ros.org/en/humble/_images/graph.png)

This is a simplified view of the ROS 2 graph. We will explore the communication patterns in more detail in the coming weeks.

## Your First ROS 2 Workspace

A ROS 2 workspace is a directory where you will create and manage your ROS 2 projects. Let's create one.

### Workflow

1.  **Create a workspace directory**:
    ```bash
    mkdir -p ~/ros2_ws/src
    cd ~/ros2_ws
    ```
2.  **Build the workspace**:
    ```bash
    colcon build
    ```
    `colcon` is the ROS 2 build tool. It will find all the ROS 2 packages in the `src` directory and build them.

## Lab: "Hello, Robot!"

In this lab, we will create our first ROS 2 node that prints "Hello, Robot!" to the console.

### Lab Steps

1.  Navigate to your workspace's `src` directory:
    ```bash
    cd ~/ros2_ws/src
    ```
2.  Create a new ROS 2 package:
    ```bash
    ros2 pkg create --build-type ament_python --node-name hello_robot my_first_package
    ```
3.  Open the `hello_robot.py` file in `my_first_package/my_first_package/` and replace the contents with:
    ```python
    import rclpy
    from rclpy.node import Node

    class HelloRobotNode(Node):
        def __init__(self):
            super().__init__('hello_robot_node')
            self.get_logger().info('Hello, Robot!')

    def main(args=None):
        rclpy.init(args=args)
        node = HelloRobotNode()
        rclpy.spin(node)
        rclpy.shutdown()

    if __name__ == '__main__':
        main()
    ```
4.  Open `package.xml` and add the following lines inside the `<export>` tag:
    ```xml
    <exec_depend>rclpy</exec_depend>
    <exec_depend>std_msgs</exec_depend>
    ```
5.  Open `setup.py` and modify the `entry_points` to look like this:
    ```python
    entry_points={
        'console_scripts': [
            'hello_robot = my_first_package.hello_robot:main',
        ],
    },
    ```
6.  Build and run your node:
    ```bash
    cd ~/ros2_ws
    colcon build
    source install/setup.bash
    ros2 run my_first_package hello_robot
    ```

### Expected Outcome

You should see the following output in your terminal:
```
[INFO] [hello_robot_node]: Hello, Robot!
```

## Assignment

- Modify the `hello_robot` node to print a different message.
- Create a new package with a new node that prints a message of your choice.
- Document the steps you took in a markdown file.

Congratulations! You have taken your first step into the world of ROS 2. Next week, we will explore ROS 2 **topics**, the primary way that nodes communicate with each other.