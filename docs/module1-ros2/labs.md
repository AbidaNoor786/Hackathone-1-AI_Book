# Module 1 Labs & Assignments

This document contains the consolidated labs and assignments for the first module, "Robotic Nervous System (ROS 2)".

## Week 1 Lab: "Hello, Robot!"

**Objective**: Create, build, and run a simple ROS 2 node.

**Instructions**:

1.  Create a ROS 2 workspace named `ros2_ws`.
2.  Inside the `src` directory of the workspace, create a new ROS 2 Python package named `my_first_package`.
3.  Create a node named `hello_robot.py` in your package.
4.  The node should print the message "Hello, Robot!" to the console.
5.  Configure `package.xml` and `setup.py` to make the node executable.
6.  Build your workspace using `colcon build`.
7.  Run your node using `ros2 run`.

**Expected Outcome**: The message "[INFO] [hello_robot_node]: Hello, Robot!" is printed to the terminal.

### Week 1 Assignment

1.  Modify the `hello_robot` node to print a personalized message (e.g., "Hello, [Your Name]!").
2.  Create a second ROS 2 package and a new node within it that prints a different message.
3.  Document the steps you took to create the second package and node in a `README.md` file inside your new package.

---

## Week 2 Lab: A Simple Publisher and Subscriber

**Objective**: Understand ROS 2 topics by creating a publisher and a subscriber node.

**Instructions**:

1.  Create a new package named `my_topic_pkg`.
2.  Create a publisher node (`my_publisher.py`) that publishes a `std_msgs/String` message to a topic named `my_topic` every 0.5 seconds. The message should contain a counter (e.g., "Hello, World! 1", "Hello, World! 2", ...).
3.  Create a subscriber node (`my_subscriber.py`) that subscribes to `my_topic` and prints the received message to the console.
4.  Configure the package to make both nodes executable.
5.  Build the package and run the nodes in separate terminals.

**Expected Outcome**: The subscriber terminal should print the messages being published by the publisher.

### Week 2 Assignment

1.  Modify the publisher and subscriber to use a different message type, such as `std_msgs/Int32`. The publisher should publish an incrementing integer.
2.  Create a second subscriber node in a new file that also subscribes to the same topic. Run both subscribers at the same time.
3.  Use the `ros2 topic` command-line tool to inspect the topic. Use `ros2 topic echo /my_topic` to see the messages being published. Document your findings.

---

## Week 3 Lab: A Simple Service Client and Server

**Objective**: Understand ROS 2 services by creating a service client and server.

**Instructions**:

1.  Create a new package named `my_service_pkg`.
2.  Create a service server node (`my_server.py`) that provides a service named `add_two_ints` of type `example_interfaces/srv/AddTwoInts`. The server should add the two integers in the request and return the sum in the response.
3.  Create a service client node (`my_client.py`) that calls the `add_two_ints` service with two numbers provided as command-line arguments.
4.  Configure the package to make both nodes executable.
5.  Build the package and run the server. Then run the client from a separate terminal with two integer arguments.

**Expected Outcome**: The client should print the sum of the two numbers it sent to the server.

### Week 3 Assignment

1.  Create a custom service definition. For example, a service that takes a string and returns its length. Create a new server and client for this custom service.
2.  Use the `ros2 service` command-line tool to call your `add_two_ints` service. Try `ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 5, b: 10}"`. Document the result.
