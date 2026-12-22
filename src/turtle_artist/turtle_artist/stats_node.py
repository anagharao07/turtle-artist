import rclpy

from rclpy.node import Node
from turtlesim.msg import Pose
from std_msgs.msg import String

from turtle_artist_interfaces.srv import GetStats


class StatsNode(Node):

    def __init__(self):
        super().__init__('stats_node')

        self.total_distance = 0.0
        self.shapes_drawn = 0

        self.previous_x = None
        self.previous_y = None

        self.pose_subscription = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.pose_callback,
            10
        )

        self.shape_subscription = self.create_subscription(
            String,
            '/shape_completed',
            self.shape_callback,
            10
        )

        self.stats_service = self.create_service(
            GetStats,
            'get_stats',
            self.stats_callback
        )

    def pose_callback(self, msg):

        if self.previous_x is not None:

            distance = (
                (msg.x - self.previous_x) ** 2 +
                (msg.y - self.previous_y) ** 2
            ) ** 0.5

            self.total_distance += distance

        self.previous_x = msg.x
        self.previous_y = msg.y

    def shape_callback(self, msg):
        self.shapes_drawn += 1

    def stats_callback(self, request, response):

        response.total_distance = self.total_distance
        response.shapes_drawn = self.shapes_drawn

        return response


def main(args=None):

    rclpy.init(args=args)

    node = StatsNode()

    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()