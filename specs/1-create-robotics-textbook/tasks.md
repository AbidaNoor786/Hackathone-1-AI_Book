# Tasks: Physical AI & Humanoid Robotics Textbook

**Input**: Design documents from `specs/1-create-robotics-textbook/`
**Prerequisites**: plan.md, spec.md, data-model.md, research.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Initialize Docusaurus project in the repository root
- [X] T002 Configure `docusaurus.config.js` with book title, theme, and navigation
- [X] T003 [P] Set up Prettier for code and markdown formatting

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure for the book

- [X] T004 Create the main sidebar structure in `sidebars.js` for all 4 modules and 13 weeks
- [X] T005 [P] Create placeholder markdown files for all 13 chapters in the `docs/` directory

---

## Phase 3: User Story 1 - Robotic Nervous System (ROS 2) (Priority: P1) 🎯 MVP

**Goal**: Develop the first module of the book, covering ROS 2 fundamentals.

**Independent Test**: The ROS 2 module can be built and deployed independently. All labs and code examples for this module are functional.

### Implementation for User Story 1

- [X] T006 [US1] Write content for Module 1, Week 1: Introduction to ROS 2 in `docs/module1-ros2/week1.md`
- [X] T007 [US1] Write content for Module 1, Week 2: ROS 2 Topics in `docs/module1-ros2/week2.md`
- [X] T008 [US1] Write content for Module 1, Week 3: ROS 2 Services & Actions in `docs/module1-ros2/week3.md`
- [X] T009 [P] [US1] Create labs and assignments for Module 1

---

## Phase 4: User Story 2 - Digital Twin (Gazebo + Unity) (Priority: P2)

**Goal**: Develop the second module on simulation with Gazebo and Unity.

**Independent Test**: The simulation module's labs can be completed successfully.

### Implementation for User Story 2

- [X] T010 [US2] Write content for Module 2, Week 4: Introduction to Gazebo in `docs/module2-sim/week4.md`
- [X] T011 [US2] Write content for Module 2, Week 5: Gazebo and ROS 2 Integration in `docs/module2-sim/week5.md`
- [X] T012 [US2] Write content for Module 2, Week 6: Introduction to Unity for Robotics in `docs/module2-sim/week6.md`
- [X] T013 [P] [US2] Create labs and assignments for Module 2

---

## Phase 5: User Story 3 - AI-Robot Brain (NVIDIA Isaac) (Priority: P3)

**Goal**: Develop the third module covering NVIDIA Isaac Sim.

**Independent Test**: The NVIDIA Isaac labs and simulations run as described.

### Implementation for User Story 3

- [X] T014 [US3] Write content for Module 3, Week 7: Introduction to NVIDIA Isaac Sim in `docs/module3-isaac/week7.md`
- [X] T015 [US3] Write content for Module 3, Week 8: Isaac Sim Workflows in `docs/module3-isaac/week8.md`
- [X] T016 [US3] Write content for Module 3, Week 9: AI in Isaac Sim in `docs/module3-isaac/week9.md`
- [X] T017 [P] [US3] Create labs and assignments for Module 3

---

## Phase 6: User Story 4 - VLA Systems + Capstone (Priority: P4)

**Goal**: Develop the final module and the capstone project.

**Independent Test**: The capstone project can be completed successfully by following the instructions.

### Implementation for User Story 4

- [X] T018 [US4] Write content for Module 4, Week 10: Vision-Language-Action (VLA) Systems in `docs/module4-vla/week10.md`
- [X] T019 [US4] Write content for Module 4, Week 11: Capstone Project: Autonomous Humanoid - Part 1 in `docs/module4-vla/week11.md`
- [X] T020 [US4] Write content for Module 4, Week 12: Capstone Project: Autonomous Humanoid - Part 2 in `docs/module4-vla/week12.md`
- [X] T021 [US4] Write content for Module 4, Week 13: Capstone Project: Deployment and Evaluation in `docs/module4-vla/week13.md`
- [X] T022 [P] [US4] Create the full capstone project code and assets.

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Final review and additions to the book.

- [X] T023 [P] Write the Summary, Glossary, and Architecture Appendix in `docs/`
- [X] T024 Review and edit the entire book for clarity, consistency, and correctness
- [X] T025 Verify all labs, assignments, and code examples are functional
- [X] T026 Build the Docusaurus site and verify there are no errors
- [X] T027 Deploy the final book to GitHub Pages (requires Git remote 'origin' to be configured)

## Dependencies & Execution Order

- **Phase 1 (Setup)** must be completed first.
- **Phase 2 (Foundational)** depends on Phase 1.
- **User Story Phases (3-6)** can be worked on in parallel after Phase 2 is complete, but are presented here in order for a single author.
- **Phase N (Polish)** is the final phase.
