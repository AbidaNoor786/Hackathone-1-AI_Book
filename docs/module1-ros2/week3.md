---
sidebar_position: 3
---

# Week 3: ROS 2 Services & Actions

In the previous weeks, we've explored ROS 2 nodes and topics. Topics are great for continuous data streams, but what if you need a request/reply style of communication? For that, we have **services**. And for long-running tasks, we have **actions**.

## ROS 2 Services

Services are a request/reply communication pattern. One node (the **client**) sends a request to another node (the **server**), and the server sends back a response. This is a synchronous operation, meaning the client waits until the server responds.

![Service Client/Server](https://docs.ros.org/en/humble/_images/service_server_client.png)

### Service Definitions

Like messages for topics, services have a defined type. A service type definition is split into two parts, separated by `---`: the request and the response.

For example, the `example_interfaces/srv/AddTwoInts` service type is:
```
int64 a
int64 b
---
int64 sum
```

## Lab: A Simple Service Client and Server

In this lab, we'll create a service server that adds two integers and a client that sends requests to it.

### Lab Steps

1.  **Create a new package**:
    ```bash
    cd ~/ros2_ws/src
    ros2 pkg create --build-type ament_python --dependencies rclpy example_interfaces my_service_pkg
    ```

2.  **Create the service server**:
    Create `my_server.py` in `my_service_pkg/my_service_pkg/`:
    ```python
    from example_interfaces.srv import AddTwoInts
    import rclpy
    from rclpy.node import Node

    class MyServer(Node):
        def __init__(self):
            super().__init__('my_server')
            self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.add_two_ints_callback)

        def add_two_ints_callback(self, request, response):
            response.sum = request.a + request.b
            self.get_logger().info(f'Incoming request\na: {request.a} b: {request.b}')
            return response

    def main(args=None):
        rclpy.init(args=args)
        my_server = MyServer()
        rclpy.spin(my_server)
        rclpy.shutdown()

    if __name__ == '__main__':
        main()
    ```

3.  **Create the service client**:
    Create `my_client.py` in `my_service_pkg/my_service_pkg/`:
    ```python
    import sys
    from example_interfaces.srv import AddTwoInts
    import rclpy
    from rclpy.node import Node

    class MyClient(Node):
        def __init__(self):
            super().__init__('my_client')
            self.cli = self.create_client(AddTwoInts, 'add_two_ints')
            while not self.cli.wait_for_service(timeout_sec=1.0):
                self.get_logger().info('service not available, waiting again...')
            self.req = AddTwoInts.Request()

        def send_request(self, a, b):
            self.req.a = a
            self.req.b = b
            return self.cli.call_async(self.req)

    def main(args=None):
        rclpy.init(args=args)
        my_client = MyClient()
        future = my_client.send_request(int(sys.argv[1]), int(sys.argv[2]))
        rclpy.spin_until_future_complete(my_client, future)
        response = future.result()
        my_client.get_logger().info(
            f'Result of add_two_ints: for {sys.argv[1]} + {sys.argv[2]} = {response.sum}')
        my_client.destroy_node()
        rclpy.shutdown()

    if __name__ == '__main__':
        main()
    ```

4.  **Update `setup.py`**:
    ```python
    entry_points={
        'console_scripts': [
            'my_server = my_service_pkg.my_server:main',
            'my_client = my_service_pkg.my_client:main',
        ],
    },
    ```

5.  **Build and run**:
    ```bash
    cd ~/ros2_ws
    colcon build --packages-select my_service_pkg
    source install/setup.bash
    ```
    In one terminal, run the server:
    ```bash
    ros2 run my_service_pkg my_server
    ```
    In another, run the client with two numbers as arguments:
    ```bash
    ros2 run my_service_pkg my_client 2 3
    ```

## ROS 2 Actions

Actions are for long-running, asynchronous tasks that provide feedback. Think of a robot navigating to a goal. This might take a while, and you'd want to know how it's progressing.

An action consists of three parts:
- A **goal**: What to do.
- **Feedback**: Updates on the progress.
- A **result**: The final outcome.

We will cover actions in more detail in a later module, as they are a more advanced topic.

## Assignment

- Create a new service with a custom service definition.
- Use the `ros2 service` command-line tool to call your service.

This concludes our introduction to the fundamental communication patterns in ROS 2. You are now equipped with the basic knowledge to start building your own robotics applications. In the next module, we will learn how to simulate robots in virtual environments.
