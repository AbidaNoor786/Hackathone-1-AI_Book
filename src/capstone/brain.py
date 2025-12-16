import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import PoseStamped

# A mock service for receiving language commands
from example_interfaces.srv import AddTwoInts

class BrainNode(Node):
    def __init__(self):
        super().__init__('brain_node')
        self.srv = self.create_service(AddTwoInts, 'execute_command', self.execute_command_callback)
        self.object_subscription = self.create_subscription(
            String,
            'detected_objects',
            self.object_listener_callback,
            10)
        self.target_publisher = self.create_publisher(PoseStamped, 'target_pose', 10)
        self.detected_objects = {}

    def object_listener_callback(self, msg):
        parts = msg.data.split(',')
        if len(parts) == 3:
            color, x, y = parts
            self.detected_objects[color] = (float(x), float(y))

    def execute_command_callback(self, request, response):
        # This is a mock service. A real implementation would use a custom
        # service type for language commands.
        # We use the 'a' field to represent the color. 1=red, 2=blue, etc.
        
        target_color = "red" # Mocking the command parsing
        
        if target_color in self.detected_objects:
            x, y = self.detected_objects[target_color]
            self.get_logger().info(f'Found {target_color} object at {x}, {y}.')

            # In a real system, you would convert the 2D pixel coordinates
            # to a 3D grasp pose. Here we just publish a dummy pose.
            target_pose = PoseStamped()
            target_pose.header.frame_id = "camera_link" # Or your camera frame
            target_pose.pose.position.x = 0.5 # Dummy value
            target_pose.pose.position.y = -0.1 # Dummy value
            target_pose.pose.position.z = 0.2 # Dummy value
            
            self.target_publisher.publish(target_pose)
            response.sum = 1 # Representing success
        else:
            self.get_logger().info(f'Could not find {target_color} object.')
            response.sum = 0 # Representing failure

        return response

def main(args=None):
    rclpy.init(args=args)
    brain_node = BrainNode()
    rclpy.spin(brain_node)
    brain_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
