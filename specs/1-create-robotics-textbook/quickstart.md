# Quickstart: Lab Environment Setup

This guide provides the steps to set up a local development environment for the labs in this book.

## System Requirements

- **Operating System**: Ubuntu 22.04 LTS (Jammy Jellyfish) is recommended. Other Linux distributions may work but are not officially supported. Windows and macOS are not supported for the core labs due to ROS 2 and simulation tool limitations.
- **Processor**: 64-bit, 8-core processor (Intel Core i7 or AMD Ryzen 7 equivalent) or better.
- **Memory**: 32 GB RAM or more.
- **Storage**: 100 GB of free disk space. An SSD is highly recommended.
- **Graphics Card**: NVIDIA GPU with 8 GB of VRAM or more. An RTX 3070 or better is recommended for a smooth experience with Isaac Sim.

## Software Installation

### 1. ROS 2 Humble Hawksbill

Follow the official ROS 2 documentation to install ROS 2 Humble Hawksbill:
[https://docs.ros.org/en/humble/Installation.html](https://docs.ros.org/en/humble/Installation.html)

### 2. Gazebo 11

Gazebo 11 is the recommended version for compatibility with ROS 2 Humble.
```bash
sudo apt-get install gazebo11 libgazebo11-dev
```

### 3. NVIDIA Isaac Sim

- Install NVIDIA Omniverse Launcher.
- From the Omniverse Launcher, install Isaac Sim.
- Refer to the official Isaac Sim documentation for detailed installation and setup instructions.
- [NEEDS CLARIFICATION: Link to specific Isaac Sim version and setup guide once researched].

### 4. Unity

- Install Unity Hub.
- From Unity Hub, install the recommended Unity version.
- [NEEDS CLARIFICATION: Link to specific Unity version, render pipeline, and any required assets once researched].

### 5. Docusaurus

For working on the textbook content itself:
```bash
npm install
```

## Environment Check

After installing all the required software, you can run a check to ensure everything is set up correctly.

```bash
# Check ROS 2
source /opt/ros/humble/setup.bash
ros2 doctor

# Check Gazebo
gazebo --version

# Check NVIDIA Isaac Sim
# (Run from Omniverse Launcher)

# Check Docusaurus
npm start
```

This quickstart guide will be updated with more specific details and troubleshooting tips as the project progresses.
