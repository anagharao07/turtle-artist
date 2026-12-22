import rclpy
import math

from rclpy.node import Node
from geometry_msgs.msg import Twist
from tf2_ros import Buffer, TransformListener


class TF2Follower(Node):

    def __init__(self):
        super().__init__('tf2_follower')

        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(
            self.tf_buffer,
            self
        )

        self.publisher = self.create_publisher(
            Twist,
            '/turtle2/cmd_vel',
            10
        )

        self.timer = self.create_timer(
            0.1,
            self.follow_callback
        )

    def follow_callback(self):

        try:
            transform = self.tf_buffer.lookup_transform(
                'turtle2',
                'turtle1',
                rclpy.time.Time()
            )

        except Exception:
            return

        x = transform.transform.translation.x
        y = transform.transform.translation.y

        distance = math.sqrt(x * x + y * y)
        angle = math.atan2(y, x)

        msg = Twist()

        if distance > 1.0:
            msg.linear.x = 1.5 * distance
            msg.angular.z = 4.0 * angle

        else:
            msg.linear.x = 0.0
            msg.angular.z = 0.0

        self.publisher.publish(msg)


def main(args=None):

    rclpy.init(args=args)

    node = TF2Follower()

    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()