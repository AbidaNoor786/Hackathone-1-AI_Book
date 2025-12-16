---
sidebar_position: 2
---

# Week 2: ROS 2 Topics

In the last lesson, we learned about ROS 2 nodes and how they form the basic building blocks of a ROS 2 system. This week, we're going to dive into **topics**, which are the primary way that nodes communicate with each other.

## What are Topics?

Topics are named buses over which nodes exchange messages. Topics are one of the main ways that data is moved between nodes. You can think of them as the streets in a city, and the messages are the vehicles that travel on those streets.

### The Publisher/Subscriber Model

ROS 2 topics use a **publisher/subscriber** model.

- A **publisher** is a node that sends out data on a topic.
- A **subscriber** is a node that receives data on a topic.

A single topic can have multiple publishers and multiple subscribers. This creates a decoupled architecture where nodes don't need to know about the existence of other nodes; they only need to know the name and type of the topic.

![Publisher/Subscriber Model](https://docs.ros.org/en/humble/_images/topic_pub_sub.png)

## Messages

Messages are the data structures that are sent on topics. ROS 2 comes with a rich set of predefined message types, and you can also define your own.

### Standard Message Types

Some common standard message types include:

- `std_msgs/String`: A simple string of text.
- `std_msgs/Int32`: A 32-bit integer.
- `geometry_msgs/Twist`: Represents velocity in free space.
- `sensor_msgs/Image`: An image from a camera.

## Lab: A Simple Publisher and Subscriber

In this lab, we will create two nodes: a publisher that sends out a "Hello, World!" message on a topic, and a subscriber that listens to that topic and prints the message to the console.

### Lab Steps

1.  **Create a new package**:
    ```bash
    cd ~/ros2_ws/src
    ros2 pkg create --build-type ament_python --dependencies rclpy std_msgs my_topic_pkg
    ```

2.  **Create the publisher node**:
    Create a file named `my_publisher.py` in `my_topic_pkg/my_topic_pkg/` with the following content:
    ```python
    import rclpy
    from rclpy.node import Node
    from std_msgs.msg import String

    class MyPublisher(Node):
        def __init__(self):
            super().__init__('my_publisher')
            self.publisher_ = self.create_publisher(String, 'my_topic', 10)
            timer_period = 0.5  # seconds
            self.timer = self.create_timer(timer_period, self.timer_callback)
            self.i = 0

        def timer_callback(self):
            msg = String()
            msg.data = f'Hello, World! {self.i}'
            self.publisher_.publish(msg)
            self.get_logger().info(f'Publishing: "{msg.data}"')
            self.i += 1

    def main(args=None):
        rclpy.init(args=args)
        my_publisher = MyPublisher()
        rclpy.spin(my_publisher)
        my_publisher.destroy_node()
        rclpy.shutdown()

    if __name__ == '__main__':
        main()
    ```

3.  **Create the subscriber node**:
    Create a file named `my_subscriber.py` in `my_topic_pkg/my_topic_pkg/` with the following content:
    ```python
    import rclpy
    from rclpy.node import Node
    from std_msgs.msg import String

    class MySubscriber(Node):
        def __init__(self):
            super().__init__('my_subscriber')
            self.subscription = self.create_subscription(
                String,
                'my_topic',
                self.listener_callback,
                10)
            self.subscription  # prevent unused variable warning

        def listener_callback(self, msg):
            self.get_logger().info(f'I heard: "{msg.data}"')

    def main(args=None):
        rclpy.init(args=args)
        my_subscriber = MySubscriber()
        rclpy.spin(my_subscriber)
        my_subscriber.destroy_node()
        rclpy.shutdown()

    if __name__ == '__main__':
        main()
    ```

4.  **Update `setup.py`**:
    Open `setup.py` and add the following `entry_points`:
    ```python
    entry_points={
        'console_scripts': [
            'my_publisher = my_topic_pkg.my_publisher:main',
            'my_subscriber = my_topic_pkg.my_subscriber:main',
        ],
    },
    ```

5.  **Build and run**:
    ```bash
    cd ~/ros2_ws
    colcon build --packages-select my_topic_pkg
    source install/setup.bash
    ```
    In one terminal, run the publisher:
    ```bash
    ros2 run my_topic_pkg my_publisher
    ```
    In another terminal, run the subscriber:
    ```bash
    ros2 run my_topic_pkg my_subscriber
    ```

### Expected Outcome

In the publisher terminal, you will see the "Publishing..." messages. In the subscriber terminal, you will see the "I heard..." messages.

## Assignment

- Modify the publisher to send a different message type (e.g., `std_msgs/Int32`).
- Create a second subscriber that also listens to the same topic.
- Use the `ros2 topic` command-line tool to inspect the topic and messages.

This week, you have learned the fundamentals of ROS 2 topics, the most common communication method in ROS. Next week, we will explore **services** and **actions**, which are used for request/reply and long-running tasks.