---
sidebar_position: 5
---

# Week 5: Gazebo and ROS 2 Integration

Last week, we learned how to create models and worlds in Gazebo. This week, we will bridge the gap between Gazebo and ROS 2, allowing our ROS 2 nodes to control and receive data from a simulated robot. This is the essence of **sim-to-real**: developing and testing our robotics software in simulation before deploying it to a physical robot.

## The Gazebo-ROS 2 Bridge

The key to integrating Gazebo and ROS 2 is the `gazebo_ros_pkgs` package. This package provides a set of plugins that expose Gazebo's functionality through ROS 2 topics, services, and actions.

### Gazebo Plugins

A Gazebo plugin is a shared library that is loaded by Gazebo at runtime. Plugins can be used to control a robot, simulate sensors, and interact with the world. The `gazebo_ros_pkgs` provide plugins that create a ROS 2 interface for these functionalities.

For example, the `gazebo_ros_diff_drive` plugin can be used to control a differential drive robot (a robot with two wheels) by subscribing to a `geometry_msgs/Twist` topic.

## Lab: Controlling a Robot with ROS 2

In this lab, we will take the robot we created last week and add the differential drive plugin to control it with ROS 2.

### Lab Steps

1.  **Update the SDF file**:
    Modify the `model.sdf` file for your robot to include the differential drive plugin. You will need to add wheels and the plugin definition.

    Here is an example of a robot with wheels and the diff-drive plugin:
    ```xml
    <sdf version='1.7'>
      <model name='my_diff_drive_robot'>
        <link name='chassis'>
          ... (chassis definition from last week) ...
        </link>

        <link name='left_wheel'>
          <pose>-0.1 0.15 0.1 0 1.5707 0</pose>
          ... (wheel definition) ...
        </link>

        <link name='right_wheel'>
          <pose>0.1 0.15 0.1 0 1.5707 0</pose>
          ... (wheel definition) ...
        </link>

        <joint name='left_wheel_joint' type='revolute'>
          <parent>chassis</parent>
          <child>left_wheel</child>
          ... (joint definition) ...
        </joint>

        <joint name='right_wheel_joint' type='revolute'>
          <parent>chassis</parent>
          <child>right_wheel</child>
          ... (joint definition) ...
        </joint>

        <plugin name='gazebo_ros_diff_drive' filename='libgazebo_ros_diff_drive.so'>
          <ros>
            <namespace>/</namespace>
            <remapping>cmd_vel:=cmd_vel_diff</remapping>
          </ros>
          <update_rate>30</update_rate>
          <left_joint>left_wheel_joint</left_joint>
          <right_joint>right_wheel_joint</right_joint>
          <wheel_separation>0.3</wheel_separation>
          <wheel_diameter>0.2</wheel_diameter>
          <max_wheel_torque>200</max_wheel_torque>
          <max_wheel_acceleration>10.0</max_wheel_acceleration>
          <command_topic>cmd_vel</command_topic>
          <odometry_topic>odom</odometry_topic>
          <odometry_frame>odom</odometry_frame>
          <robot_base_frame>chassis</robot_base_frame>
        </plugin>
      </model>
    </sdf>
    ```
    *(Note: The full SDF for a differential drive robot is complex and requires defining the wheel links and joints properly. You can find many examples online.)*

2.  **Create a launch file**:
    A launch file is a convenient way to start multiple nodes and a Gazebo simulation at once. Create a `my_robot_launch.py` file in your package:
    ```python
    from launch import LaunchDescription
    from launch_ros.actions import Node
    from launch.actions import ExecuteProcess

    def generate_launch_description():
        return LaunchDescription([
            ExecuteProcess(
                cmd=['gazebo', '--verbose', '-s', 'libgazebo_ros_init.so', '-s', 'libgazebo_ros_factory.so'],
                output='screen'
            ),
            Node(
                package='gazebo_ros',
                executable='spawn_entity.py',
                arguments=['-entity', 'my_diff_drive_robot', '-file', 'path/to/your/model.sdf'],
                output='screen'
            ),
        ])
    ```
    *(You will need to replace `path/to/your/model.sdf` with the actual path)*

3.  **Build and launch**:
    ```bash
    cd ~/ros2_ws
    colcon build
    source install/setup.bash
    ros2 launch my_gazebo_pkg my_robot_launch.py
    ```

4.  **Control the robot**:
    Open a new terminal and use the `ros2 topic pub` command to send a `Twist` message to the `/cmd_vel` topic:
    ```bash
    ros2 topic pub --rate 1 /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.5, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.5}}"
    ```

### Expected Outcome

The robot should move forward and turn in the Gazebo simulation.

## Simulating Sensors

The `gazebo_ros_pkgs` also provide plugins for simulating sensors. For example, the `gazebo_ros_camera` plugin can be used to simulate a camera that publishes images to a ROS 2 topic.

## Assignment

- Add a camera sensor to your robot's SDF file.
- Use `ros2 topic echo` to view the image data being published.
- Write a simple ROS 2 node that subscribes to the camera topic and displays the image using OpenCV.

By integrating ROS 2 with Gazebo, we can now develop and test our robotics software in a realistic simulation environment. Next week, we will explore another powerful simulator: **Unity**.