# Architecture Appendix

This appendix provides an overview of the high-level architecture for the Physical AI & Humanoid Robotics Textbook.

## Book Structure Overview

The textbook is structured as a Docusaurus website, comprising four main modules, each covering a distinct but interconnected aspect of Physical AI and Humanoid Robotics. Each module is further broken down into weekly chapters, aligning with a 13-week academic course structure.

```
aibook/ (Project Root)
├── docs/                               # All markdown content for the book
│   ├── module1-ros2/                   # Module 1: Robotic Nervous System (ROS 2)
│   │   ├── week1.md                    # Chapter content for Week 1
│   │   ├── week2.md                    # Chapter content for Week 2
│   │   ├── week3.md                    # Chapter content for Week 3
│   │   └── labs.md                     # Consolidated labs and assignments for Module 1
│   ├── module2-sim/                    # Module 2: Digital Twin (Gazebo + Unity)
│   │   ├── week4.md                    # ...and so on for subsequent weeks
│   │   ├── week5.md
│   │   ├── week6.md
│   │   └── labs.md
│   ├── module3-isaac/                  # Module 3: AI-Robot Brain (NVIDIA Isaac)
│   │   ├── week7.md
│   │   ├── week8.md
│   │   ├── week9.md
│   │   └── labs.md
│   ├── module4-vla/                    # Module 4: VLA Systems + Capstone
│   │   ├── week10.md
│   │   ├── week11.md
│   │   ├── week12.md
│   │   ├── week13.md
│   │   └── labs.md
│   ├── summary.md                      # Book Summary
│   ├── glossary.md                     # Glossary of Terms
│   └── appendix.md                     # Architecture Appendix (this file)
├── src/                                # Docusaurus React components and assets
│   ├── components/                     # Custom React components (e.g., for interactive labs)
│   └── capstone/                       # Capstone project ROS 2 Python package
│       ├── perception.py
│       ├── control.py
│       ├── brain.py
│       ├── capstone.launch.py
│       ├── package.xml
│       └── setup.py
├── static/                             # Static assets like images, favicon
│   └── img/
├── docusaurus.config.ts                # Docusaurus configuration file
├── sidebars.ts                         # Defines the navigation sidebar structure
├── package.json                        # Node.js project dependencies (Docusaurus, React)
├── tsconfig.json                       # TypeScript configuration
├── .prettierrc                         # Prettier configuration
├── .prettierignore                     # Files to ignore for Prettier
├── .gitignore                          # Git ignore file
└── README.md                           # Project README
```

## Technology Stack

### Docusaurus Ecosystem
-   **Docusaurus**: Static site generator for documentation.
-   **React**: JavaScript library for building user interfaces (used by Docusaurus for components).
-   **MDX**: Allows embedding React components within Markdown content for enhanced interactivity.

### Robotics Software
-   **ROS 2 Humble Hawksbill**: The core middleware for inter-robot and intra-robot communication.
-   **Python 3.9+**: Primary language for ROS 2 nodes and AI/robotics algorithms.
-   **OpenCV**: Library for computer vision tasks, used in perception systems.

### Simulation Environments
-   **Gazebo**: Open-source 3D robotics simulator (used for foundational simulation).
-   **Unity**: High-fidelity game engine extended for robotics simulation (used for advanced visuals and custom environments).
-   **NVIDIA Isaac Sim**: NVIDIA's physics-accurate, photorealistic simulator built on Omniverse (used for AI training, synthetic data generation, and complex robotics scenarios).

### AI/ML Tools
-   **NVIDIA Isaac Gym**: High-performance reinforcement learning framework integrated with Isaac Sim.
-   (Implicit) **TensorFlow/PyTorch**: Frameworks for training deep learning models (used in AI labs).

## Key Workflows

### 1. Content Authoring
-   Content is written in Markdown/MDX files within the `docs/` directory.
-   Organized hierarchically by `module` and `week`.
-   `sidebars.ts` defines the navigation.
-   Adheres to constitutional principles of clarity, accuracy, and rigor.

### 2. Lab Development & Reproducibility
-   Code examples and lab instructions are embedded directly within markdown files.
-   Separate ROS 2 Python packages (e.g., `src/capstone/`) contain the runnable code for labs and projects.
-   Quickstart guides facilitate environment setup (`quickstart.md`).
-   Verification of all code examples and simulations is a critical step.

### 3. Build and Deployment
-   The Docusaurus site is built into static HTML, CSS, and JavaScript files.
-   Deployment target is GitHub Pages, requiring a specific `baseUrl` and `organizationName`/`projectName` configuration in `docusaurus.config.ts`.
-   `npm run build` generates the deployable artifacts.

### 4. Simulation Integration
-   ROS 2 bridges facilitate communication between ROS 2 nodes and simulators (Gazebo-ROS 2, Unity Robotics Hub, Isaac Sim ROS 2 Bridge).
-   SDF/URDF models define robot mechanics and sensor configurations within simulators.

This architecture aims to provide a robust, maintainable, and highly reproducible framework for delivering a comprehensive textbook on Physical AI and Humanoid Robotics.