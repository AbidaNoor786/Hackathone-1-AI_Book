---
sidebar_position: 6
---

# Week 6: Introduction to Unity for Robotics

While Gazebo is a powerful and widely used simulator in the ROS community, **Unity** has emerged as a compelling alternative, especially for applications that require high-fidelity graphics, complex environments, and advanced AI. This week, we will get an introduction to using Unity for robotics simulation.

## Why Unity for Robotics?

Unity is a professional game engine that has been extended for robotics simulation. It offers several advantages:

- **Stunning Visuals**: Unity's rendering capabilities are state-of-the-art, allowing for the creation of highly realistic and visually appealing simulation environments.
- **Rich Asset Ecosystem**: The Unity Asset Store provides a vast library of 3D models, textures, and tools that can be used to build complex worlds.
- **Advanced AI and ML**: Unity has strong support for machine learning with tools like ML-Agents, making it a great platform for training and testing AI-powered robots.
- **Cross-platform**: Unity can deploy to a wide range of platforms, which can be useful for certain robotics applications.

![Unity Robotics](https://blogs.unity3d.com/wp-content/uploads/2021/09/Unity-for-robotics-explainer-and-three-use-cases-to-know_social.png)

## The Unity Robotics Hub

To facilitate robotics simulation in Unity, the Unity team has created the **Unity Robotics Hub**. This is a collection of packages that provide ROS 2 integration, tutorials, and example projects.

### Key Packages

- **ROS TCPEndpoint**: The core package that provides the communication bridge between ROS 2 and Unity.
- **Unity Robotics Visualizations**: A package for visualizing ROS 2 data (e.g., laser scans, trajectories) within the Unity editor.
- **URDF Importer**: A tool to import URDF (Unified Robot Description Format) files into Unity, making it easy to use existing robot models.

## Lab: Your First Unity Robotics Project

In this lab, we will set up a simple Unity project, import a robot, and connect it to ROS 2.

### Lab Steps

1.  **Install Unity and the Robotics Hub**:
    - Install the recommended version of Unity via the Unity Hub.
    - Create a new 3D project.
    - Follow the instructions on the [Unity Robotics Hub GitHub](https://github.com/Unity-Technologies/Unity-Robotics-Hub) to install the necessary packages.

2.  **Import a Robot**:
    - Find a URDF file for a simple robot (e.g., the TurtleBot3).
    - Use the URDF Importer to import the robot into your Unity scene.

3.  **Connect to ROS 2**:
    - Add the `ROSConnection` component to an object in your scene.
    - Configure the connection settings to match your ROS 2 environment.

4.  **Create a Simple Publisher**:
    - Create a C# script in Unity that publishes a simple message to a ROS 2 topic. For example, you can publish the robot's position.
    ```csharp
    using UnityEngine;
    using Unity.Robotics.ROSTCPConnector;
    using RosMessageTypes.Geometry;

    public class RobotPositionPublisher : MonoBehaviour
    {
        ROSConnection ros;
        public string topicName = "robot_position";
        public float publishMessageFrequency = 0.5f;
        private float timeElapsed;

        void Start()
        {
            ros = ROSConnection.GetOrCreateInstance();
            ros.RegisterPublisher<PointMsg>(topicName);
        }

        void Update()
        {
            timeElapsed += Time.deltaTime;
            if (timeElapsed > publishMessageFrequency)
            {
                PointMsg point = new PointMsg(
                    transform.position.x,
                    transform.position.y,
                    transform.position.z
                );
                ros.Publish(topicName, point);
                timeElapsed = 0;
            }
        }
    }
    ```
5.  **Run the simulation**:
    - Start your Unity scene.
    - In a terminal, use `ros2 topic echo` to see the position data being published from Unity.

### Expected Outcome

You should see the robot's position being published on a ROS 2 topic, which you can view in your terminal.

## Assignment

- Create a ROS 2 node that subscribes to the position topic from Unity and prints the data.
- Explore the Unity Asset Store and find a 3D model for an interesting environment. Import it into your scene.
- Try to control the robot in Unity by publishing to a `Twist` topic from a ROS 2 node.

Unity offers a powerful and visually rich alternative to Gazebo for robotics simulation. In the next module, we will dive deep into a specialized Unity-based simulator: **NVIDIA Isaac Sim**.