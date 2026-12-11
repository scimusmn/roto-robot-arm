import math
import rclpy
from rclpy.node import Node
from xarm_msgs.msg import RobotMsg

class XArmJointDisplay(Node):
    def __init__(self):
        super().__init__('xarm_joint_display')
        # Subscribe to the xArm robot_states topic
        self.subscription = self.create_subscription(
            RobotMsg,
            '/ufactory/robot_states',
            self.listener_callback,
            10
        )

    def listener_callback(self, msg):
        # msg.angle holds the current joint angles in radians
        angles_deg = [
            f"J{i+1}: {rad:.4f}rad"
            for i, rad in enumerate(msg.angle)
        ]
        
        print(f"\rCurrent Joints -> {' | '.join(angles_deg)}   ", end='', flush=True)

def main(args=None):
    rclpy.init(args=args)
    node = XArmJointDisplay()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        print()
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()

