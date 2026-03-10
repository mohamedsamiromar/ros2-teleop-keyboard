#!/usr/bin/env python3
# This shebang allows the script to be run as an executable in Linux/macOS

import rclpy  # ROS2 Python client library
from rclpy.node import Node  # Base class for ROS2 nodes
from geometry_msgs.msg import Twist  # Standard message for robot velocity

import sys
import select
import termios
import tty

# Key mapping for robot movement
move_bindings = {
    'w': (1.0, 0.0),  # Forward: linear=1, angular=0
    's': (-1.0, 0.0), # Backward: linear=-1, angular=0
    'a': (0.0, 1.0),  # Rotate left: linear=0, angular=1
    'd': (0.0, -1.0)  # Rotate right: linear=0, angular=-1
}

def get_key():
    """Reads a single keypress from the terminal without waiting for Enter."""
    fd = sys.stdin.fileno()           # File descriptor for stdin
    old_settings = termios.tcgetattr(fd)  # Save terminal settings
    try:
        tty.setraw(fd)               # Switch to raw mode to get key immediately
        rlist, _, _ = select.select([fd], [], [], 0.1)  # Wait up to 0.1s for input
        if rlist:
            key = sys.stdin.read(1)  # Read one character
        else:
            key = ''
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)  # Restore settings
    return key

class TeleopNode(Node):
    """ROS2 Node to read keyboard input and publish Twist messages."""
    def __init__(self):
        super().__init__('teleop_node')  # Initialize node with name "teleop_node"
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)
        # Publish Twist messages to topic "cmd_vel" with queue size 10
        self.linear_speed = 0.5  # Default linear speed
        self.angular_speed = 1.0 # Default angular speed
        self.get_logger().info("Teleop node started. Use WASD keys to move the robot.")

    def run(self):
        """Main loop to read keys and publish velocity commands."""
        try:
            while True:
                key = get_key()
                if key in move_bindings:
                    linear, angular = move_bindings[key]
                    msg = Twist()
                    msg.linear.x = linear * self.linear_speed
                    msg.angular.z = angular * self.angular_speed
                    self.publisher_.publish(msg)
                    self.get_logger().info(f'Publishing: linear={msg.linear.x}, angular={msg.angular.z}')
                elif key == '\x03':  # Ctrl-C to quit
                    break
                else:
                    # Stop if any other key is pressed
                    msg = Twist()
                    self.publisher_.publish(msg)
        except Exception as e:
            self.get_logger().error(f"Error: {e}")

def main(args=None):
    rclpy.init(args=args)              # Initialize ROS2 Python client library
    node = TeleopNode()                # Create node instance
    node.run()                         # Run main loop
    node.destroy_node()                # Clean up node before exiting
    rclpy.shutdown()                   # Shutdown ROS2

if __name__ == '__main__':
    main()