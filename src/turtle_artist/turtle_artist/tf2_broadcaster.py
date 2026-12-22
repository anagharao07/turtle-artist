import rclpy
import math

from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster


class TF2Broadcaster(Node):

    def __init__(self):
        super().__init__('tf2_broadcaster')

        self.broadcaster = TransformBroadcaster(self)

        self.turtle1_subscription = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.turtle1_callback,
            10
        )

        self.turtle2_subscription = self.create_subscription(
            Pose,
            '/turtle2/pose',
            self.turtle2_callback,
            10
        )

    def turtle1_callback(self, msg):
        self.publish_transform(msg, 'turtle1')

    def turtle2_callback(self, msg):
        self.publish_transform(msg, 'turtle2')

    def publish_transform(self, msg, child_frame):

        transform = TransformStamped()

        transform.header.stamp = self.get_clock().now().to_msg()
        transform.header.frame_id = 'world'
        transform.child_frame_id = child_frame

        transform.transform.translation.x = msg.x
        transform.transform.translation.y = msg.y
        transform.transform.translation.z = 0.0

        transform.transform.rotation.x = 0.0
        transform.transform.rotation.y = 0.0
        transform.transform.rotation.z = math.sin(msg.theta / 2)
        transform.transform.rotation.w = math.cos(msg.theta / 2)

        self.broadcaster.sendTransform(transform)


def main(args=None):

    rclpy.init(args=args)

    node = TF2Broadcaster()

    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()