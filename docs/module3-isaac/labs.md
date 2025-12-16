# Module 3 Labs & Assignments

This document contains the consolidated labs and assignments for the third module, "AI-Robot Brain (NVIDIA Isaac)".

## Week 7 Lab: Your First Isaac Sim Project

**Objective**: Get acquainted with the Isaac Sim interface and create a simple scene.

**Instructions**:

1.  Launch Isaac Sim from the Omniverse Launcher.
2.  Create a new, empty scene.
3.  Add a ground plane to the scene.
4.  From the content browser, drag and drop a Carter robot into your scene.
5.  Press the "Play" button to start the simulation.
6.  Use your mouse to navigate the scene and the transform gizmos to move the robot.

### Week 7 Assignment

1.  Explore the different pre-built robots and environments available in the Isaac Sim content browser.
2.  Create a simple scene with several primitive shapes (boxes, spheres, cylinders).
3.  Write a simple Python script to programmatically move one of the objects in your scene. You can find documentation and examples for Python scripting in the Isaac Sim documentation.

---

## Week 8 Lab: Controlling a Robot from ROS 2

**Objective**: Use the ROS 2 bridge to control a robot in Isaac Sim from a ROS 2 node.

**Instructions**:

1.  Open the Carter ROS 2 example scene in Isaac Sim.
2.  Start the simulation.
3.  In a terminal, use `ros2 topic pub` to send a `geometry_msgs/Twist` message to the `/cmd_vel` topic.

**Expected Outcome**: The Carter robot should move in the Isaac Sim environment in response to your ROS 2 messages.

### Week 8 Assignment

1.  Modify the Carter example to publish the robot's camera feed to a ROS 2 topic.
2.  Write a ROS 2 Python node that subscribes to the camera topic and uses OpenCV to display the image.
3.  Use the "Synthetic Data Recorder" tool in Isaac Sim to generate a small dataset of images with bounding boxes of objects in the scene.

---

## Week 9 Lab: Object Detection with a Pre-trained Model

**Objective**: Use a pre-trained AI model to perform object detection in Isaac Sim.

**Instructions**:

1.  Load the object detection example scene in Isaac Sim.
2.  Run the simulation and observe the bounding boxes being drawn around objects.
3.  Examine the Python script to understand how the model is loaded and how inference is performed.
4.  Modify the script to publish the detected bounding boxes to a ROS 2 topic.

**Expected Outcome**: Bounding boxes are drawn around objects in the scene, and the bounding box data is published to a ROS 2 topic.

### Week 9 Assignment

1.  Train your own simple object detection model. You can use a tool like TensorFlow or PyTorch. Use the dataset you generated in the Week 8 assignment to train your model.
2.  Explore the reinforcement learning examples provided with Isaac Gym. Try to train one of the provided agents (e.g., for the Cartpole or Ant environment).
3.  (Challenge) Integrate your custom-trained object detection model into your Isaac Sim project. Use the model's output to control the robot's behavior (e.g., make the robot move towards a specific object when it is detected).
