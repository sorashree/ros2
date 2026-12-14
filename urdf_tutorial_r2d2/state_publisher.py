
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile

from geometry_msgs.msg import Quaternion, TransformStamped
from sensor_msgs.msg import JointState
from tf2_ros import TransformBroadcaster


class StatePublisher(Node):

    def __init__(self):
        super().__init__('state_publisher')

        qos_profile = QoSProfile(depth=10)

        self.joint_state_pub = self.create_publisher(
            JointState,
            'joint_states',
            qos_profile
        )

        self.broadcaster = TransformBroadcaster(
            self,
            qos=qos_profile
        )

        self.angle = 0.0
        self.tilt = 0.0
        self.swivel = 0.0
        self.height = 0.5

        self.angle_increment = math.pi / 180.0
        self.height_increment = 0.005
        self.tilt_increment = math.pi / 180.0

        self.timer = self.create_timer(1.0 / 30.0, self.publish_state)

        self.get_logger().info('R2D2 state publisher started')

    def publish_state(self):

        joint_state = JointState()
        joint_state.header.stamp = self.get_clock().now().to_msg()

        joint_state.name = ['tilt', 'swivel']
        joint_state.position = [self.tilt, self.swivel]

        self.joint_state_pub.publish(joint_state)

        transform = TransformStamped()
        transform.header.stamp = self.get_clock().now().to_msg()
        transform.header.frame_id = 'odom'
        transform.child_frame_id = 'axis'

        transform.transform.translation.x = 2.0 * math.cos(self.angle)
        transform.transform.translation.y = 2.0 * math.sin(self.angle)
        transform.transform.translation.z = self.height

        q = Quaternion()
        q.w = math.cos(self.angle / 2.0)
        q.z = math.sin(self.angle / 2.0)

        transform.transform.rotation = q

        self.broadcaster.sendTransform(transform)

        self.angle += self.angle_increment
        self.height += self.height_increment
        self.tilt += self.tilt_increment
        self.swivel += self.angle_increment / 2.0

        if self.height > 1.0 or self.height < 0.5:
            self.height_increment *= -1

        if self.tilt > math.pi / 4 or self.tilt < -math.pi / 4:
            self.tilt_increment *= -1


def main(args=None):
    rclpy.init(args=args)

    node = StatePublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
