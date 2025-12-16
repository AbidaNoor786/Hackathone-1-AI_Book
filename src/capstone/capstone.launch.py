from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='capstone',
            executable='perception',
            name='perception_node'
        ),
        Node(
            package='capstone',
            executable='control',
            name='control_node'
        ),
        Node(
            package='capstone',
            executable='brain',
            name='brain_node'
        ),
    ])
