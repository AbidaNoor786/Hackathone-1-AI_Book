# Glossary

This glossary provides definitions for key terms used throughout the textbook.

**Action (ROS 2)**: A request/reply mechanism in ROS 2 designed for long-running, asynchronous tasks, providing feedback on progress and a final result.

**ament**: The build system used by ROS 2 packages.

**Autonomous Humanoid**: A robot designed to operate without constant human intervention, resembling the human form, often capable of complex tasks.

**`colcon`**: The build tool used for compiling ROS 2 packages within a workspace.

**`cmd_vel`**: Common ROS 2 topic name (often `geometry_msgs/msg/Twist`) used to send velocity commands to a mobile robot.

**Content Block**: A generic structural element within a chapter, used to categorize different types of content (e.g., Concept, Lab, Diagram).

**`cv_bridge`**: A ROS 2 package that provides a bridge between OpenCV image messages and ROS 2 image messages.

**Digital Twin**: A virtual model of a physical object or system, used for simulation, analysis, and monitoring.

**Docusaurus**: An open-source static site generator used to build documentation websites, based on React.

**Domain Randomization**: A simulation technique used in AI training where various aspects of the virtual environment are randomly varied to improve the model's robustness and transferability to the real world.

**Foundation Model**: A large AI model (e.g., LLM, ViT) trained on vast amounts of data, capable of generalized understanding and adaptable to many downstream tasks.

**Gazebo**: A powerful open-source 3D robotics simulator offering realistic physics, sensor simulation, and ROS integration.

**`geometry_msgs`**: A ROS 2 message package containing common geometry definitions, such as points, poses, and twists.

**`hardware_interface`**: A component in ROS 2's `ros_control` framework that interfaces directly with robot hardware (motors, sensors).

**Isaac Gym**: A high-performance reinforcement learning framework integrated within NVIDIA Isaac Sim, enabling parallel training of RL agents.

**Isaac Sim**: NVIDIA's scalable robotics simulation application and synthetic data generation tool built on Omniverse, leveraging RTX technology for photorealism and accurate physics.

**Jetson**: A series of embedded computing boards from NVIDIA, designed for AI at the edge.

**`launch` file**: A Python or XML file in ROS 2 used to start and configure multiple ROS 2 nodes and processes simultaneously.

**LiDAR**: (Light Detection and Ranging) A remote sensing method that uses pulsed laser light to measure distances, often used for mapping and obstacle detection.

**MDX**: An extension of Markdown that allows embedding JSX (React components) directly within Markdown documents.

**Module**: A major thematic section of the textbook, often corresponding to several weeks of study.

**Node (ROS 2)**: An executable process that performs computation and communicates with other nodes in a ROS 2 system.

**`odom`**: Common ROS 2 topic name used to publish odometry data (robot's position and orientation over time).

**`omniverse`**: NVIDIA's platform for collaborative 3D workflows, on which Isaac Sim is built.

**OpenCV**: (Open Source Computer Vision Library) A popular library for computer vision tasks.

**Package (ROS 2)**: The fundamental unit of organization in ROS 2, containing nodes, launch files, message definitions, etc.

**Perception**: The ability of a robot to interpret its environment using sensor data.

**Physical AI**: Artificial intelligence systems that interact with the physical world through robotic bodies.

**Publisher (ROS 2)**: A node that sends messages on a specific ROS 2 topic.

**`rclpy`**: The Python client library for ROS 2.

**Reinforcement Learning (RL)**: A type of machine learning where an agent learns to make decisions by performing actions in an environment and receiving rewards or penalties.

**Robot Operating System (ROS)**: An open-source framework for robotics software development, providing tools, libraries, and conventions.

**ROS 2 Graph**: The network of all ROS 2 nodes in a system and their communication pathways.

**ROS 2 Bridge**: Functionality within a simulator (like Isaac Sim) or other external software that enables communication with a ROS 2 network.

**Sensor Simulation**: The process of generating synthetic data that mimics the output of real-world sensors (e.g., cameras, LiDAR) within a simulation environment.

**Service (ROS 2)**: A request/reply communication pattern in ROS 2 where a client sends a request to a server, and the server sends back a response.

**SDF (Simulation Description Format)**: An XML-based file format used in Gazebo to describe robots, environments, and other simulation elements.

**`setup.py`**: A Python script used to define how a Python package (including ROS 2 packages) is installed and how its executables are exposed.

**`sidebars.ts`**: The TypeScript file in Docusaurus that defines the structure and hierarchy of the navigation sidebar.

**Sim-to-Real**: The process of developing and testing robotics software in a simulated environment before deploying and refining it on a physical robot.

**`std_msgs`**: A ROS 2 message package containing common, primitive data types (e.g., String, Int32).

**Subscriber (ROS 2)**: A node that receives messages from a specific ROS 2 topic.

**Synthetic Data Generation**: The process of creating artificial data, often in simulation, to train AI models, especially useful when real-world data is scarce or difficult to label.

**Topic (ROS 2)**: A named bus over which ROS 2 nodes exchange messages, using a publisher/subscriber model.

**Universal Scene Description (USD)**: An open-source, extensible file format for 3D graphics developed by Pixar, used as the foundation for NVIDIA Omniverse and Isaac Sim.

**Unity**: A popular game engine that can be extended for high-fidelity robotics simulation.

**URDF (Unified Robot Description Format)**: An XML file format used in ROS to describe all the kinematic and dynamic properties of a robot.

**VLA (Vision-Language-Action)**: A type of AI system that processes visual input, understands natural language commands, and generates actions for a robot to achieve a goal.

**VSLAM (Visual Simultaneous Localization and Mapping)**: The process by which a robot builds a map of its surroundings while simultaneously keeping track of its own location within that map, using visual input.

**Workspace (ROS 2)**: A directory containing ROS 2 packages and build artifacts.