# Data Model: Physical AI & Humanoid Robotics Textbook

This document defines the structure and components of the textbook content.

## Key Entities

### Textbook

The root entity, representing the entire Docusaurus project.

- **Attributes**:
    - `title`: The title of the book.
    - `author`: The author(s) of the book.
    - `version`: The version of the book.
- **Relationships**:
    - Has many `Modules`.
    - Has one `Summary`, one `Glossary`, and one `Appendix`.

### Module

A major thematic section of the book.

- **Attributes**:
    - `title`: The title of the module (e.g., "Robotic Nervous System (ROS 2)").
    - `description`: A brief overview of the module's content.
- **Relationships**:
    - Belongs to a `Textbook`.
    - Has many `Chapters`.

### Chapter

A weekly unit of study within a module.

- **Attributes**:
    - `title`: The title of the chapter (e.g., "Introduction to ROS 2 Topics").
    - `week`: The week number (1-13).
- **Relationships**:
    - Belongs to a `Module`.
    - Has many `Content Blocks`.

### Content Block

A generic container for different types of content within a chapter. This allows for a flexible structure within each chapter.

- **Types**:
    - `Concept`: An explanation of a theoretical topic.
    - `Workflow`: A step-by-step guide for a process.
    - `Lab`: A hands-on exercise.
    - `Assignment`: A task for the student to complete.
    - `Diagram`: A visual illustration.
    - `CodeBlock`: A snippet of code.
- **Attributes**:
    - `type`: The type of the content block.
    - `content`: The actual content (Markdown, code, image path, etc.).
- **Relationships**:
    - Belongs to a `Chapter`.

## Structure Example

```
Textbook: "Physical AI & Humanoid Robotics Textbook"
└── Module: "1. Robotic Nervous System (ROS 2)"
    └── Chapter: "Week 1: Introduction to ROS 2"
        ├── ContentBlock (Type: Concept, Content: "What is ROS?...")
        ├── ContentBlock (Type: Diagram, Content: "/img/ros_graph.png")
        ├── ContentBlock (Type: Workflow, Content: "1. Install ROS 2...")
        ├── ContentBlock (Type: Lab, Content: "Creating your first ROS 2 node...")
        └── ContentBlock (Type: Assignment, Content: "Build a simple publisher/subscriber...")
```

## Validation Rules

- Each `Module` must have at least one `Chapter`.
- Each `Chapter` must correspond to one of the 13 weeks.
- Each `Chapter` must contain at least one of each of the following `Content Block` types: `Concept`, `Workflow`, `Lab`, and `Assignment`.
- All `CodeBlock` content must be linted and tested.
- All technical claims in `Concept` blocks must be verifiable and cited according to the constitution.
