# Research Plan: Physical AI & Humanoid Robotics Textbook

This document outlines the key research areas to be investigated before and during the development of the textbook.

## Key Research Questions

### 1. Simulation Pipeline: Gazebo vs. Isaac Sim vs. Unity

- **Objective**: Determine the primary simulation environment and the roles of each.
- **Key Questions**:
    - What are the tradeoffs (performance, features, learning curve) between Gazebo, Isaac Sim, and Unity for the labs in this book?
    - Should one be chosen as the primary tool, with others used for specific tasks?
    - How to ensure a smooth workflow between the chosen simulator(s) and ROS 2?
- **Decision Criteria**: Ease of use for students, performance on target hardware, feature set for robotics simulation, and compatibility with ROS 2.

### 2. Lab Environment: On-Premise vs. Cloud-Native

- **Objective**: Decide on the recommended setup for students to perform the labs.
- **Key Questions**:
    - What are the costs and benefits of a local (on-premise) lab setup versus a cloud-based environment (e.g., AWS RoboMaker, Isaac Sim in the cloud)?
    - What are the minimum hardware specifications for a local setup?
    - Can a hybrid approach be recommended?
- **Decision Criteria**: Accessibility for students, cost, performance, and ease of setup.

### 3. Humanoid Hardware Tiers

- **Objective**: Define recommended hardware for the capstone project.
- **Key Questions**:
    - What are the best "good, better, best" options for affordable humanoid robots (e.g., from Unitree, Robotis, Hiwonder)?
    - What are the capabilities and limitations of each tier?
    - Can a purely simulated robot be the primary recommendation, with physical hardware as an optional extension?
- **Decision Criteria**: Cost, availability, community support, and compatibility with the software stack (ROS 2, etc.).

### 4. Jetson vs. Workstation Roles

- **Objective**: Clarify the roles of edge devices (like Jetson) and workstations.
- **Key Questions**:
    - For which tasks is a workstation essential (e.g., training, heavy simulation)?
    - For which tasks is a Jetson device suitable (e.g., inference, running the robot's control stack)?
    - How to structure the labs to demonstrate the difference and the workflow between them?
- **Decision Criteria**: Real-world applicability, learning value for students, and hardware accessibility.

### 5. ROS 2 Architecture

- **Objective**: Define the standard ROS 2 architecture to be used in the book.
- **Key Questions**:
    - What is a sensible node layout for the projects in the book?
    - Which sensor packages (for camera, IMU, LiDAR) should be standardized?
    - What VSLAM (Visual Simultaneous Localization and Mapping) stack should be recommended?
- **Decision Criteria**: Robustness, ease of understanding, community adoption, and performance.

### 6. Docusaurus and MDX Best Practices

- **Objective**: Establish best practices for creating content in Docusaurus.
- **Key Questions**:
    - How to best use React components within MDX for interactive elements?
    - What is the best way to structure the sidebar and navigation for a 13-week course?
    - What are the best practices for image and video embedding?
- **Decision Criteria**: Readability, maintainability, and user experience.
