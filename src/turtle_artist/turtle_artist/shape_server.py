import rclpy
import time
import math

from rclpy.node import Node
from rclpy.action import ActionServer
from rclpy.executors import MultiThreadedExecutor
from rcl_interfaces.msg import SetParametersResult
from rclpy.action import CancelResponse

from turtle_artist_interfaces.action import DrawShape
from geometry_msgs.msg import Twist
from turtlesim.srv import SetPen
from std_msgs.msg import String
from turtle_artist.geometry_helpers import get_shape_geometry


class ShapeServer(Node):

    def __init__(self):
        super().__init__('shape_server')

        self.publisher = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )
        self.shape_publisher = self.create_publisher(
            String,
            '/shape_completed',
            10
        )

        self.declare_parameter('linear_speed', 2.0)
        self.declare_parameter('angular_speed', 1.0)

        self.declare_parameter('pen_r', 255)
        self.declare_parameter('pen_g', 255)
        self.declare_parameter('pen_b', 255)

        self.pen_client = self.create_client(
            SetPen,
            '/turtle1/set_pen'
        )

        self.add_on_set_parameters_callback(
            self.parameter_callback
        )

        self.action_server = ActionServer(
            self,
            DrawShape,
            'draw_shape',
            self.execute_callback,
            cancel_callback=self.cancel_callback
        )

    def parameter_callback(self, params):

        for param in params:

            if param.name in ['linear_speed', 'angular_speed']:
                if param.value <= 0:
                    self.get_logger().warning('Parameter rejected')
                    return SetParametersResult(
                        successful=False,
                        reason='Speed must be greater than zero'
                    )

            if param.name in ['pen_r', 'pen_g', 'pen_b']:
                if param.value < 0 or param.value > 255:
                    self.get_logger().warning('Parameter rejected')
                    return SetParametersResult(
                        successful=False,
                        reason='RGB values must be between 0 and 255'
                    )

        pen_changed = False
        for param in params:
            if param.name== 'pen_r' or param.name=='pen_g' or param.name=='pen_b':
                pen_changed = True
                

        if pen_changed:
            request = SetPen.Request()

            request.r = self.get_parameter('pen_r').value
            request.g = self.get_parameter('pen_g').value
            request.b = self.get_parameter('pen_b').value

            for param in params:
                if param.name == 'pen_r':
                    request.r = param.value
                elif param.name == 'pen_g':
                    request.g = param.value
                elif param.name == 'pen_b':
                    request.b = param.value

            request.width = 2
            request.off = 0

            self.pen_client.call_async(request)

        return SetParametersResult(successful=True)

    def move_distance(self, distance, goal_handle):

        travelled = 0.0
        previous_time = time.time()

        while travelled < distance:

            if goal_handle.is_cancel_requested:
                self.publisher.publish(Twist())
                return False

            speed = self.get_parameter('linear_speed').value

            current_time = time.time()
            elapsed = current_time - previous_time
            previous_time = current_time

            travelled += speed * elapsed

            msg = Twist()
            msg.linear.x = speed
            self.publisher.publish(msg)

            time.sleep(0.05)

        self.publisher.publish(Twist())
        return True

    def turn_angle(self, angle, goal_handle):

        turned = 0.0
        previous_time = time.time()

        while turned < angle:

            if goal_handle.is_cancel_requested:
                self.publisher.publish(Twist())
                return False

            speed = self.get_parameter('angular_speed').value

            current_time = time.time()
            elapsed = current_time - previous_time
            previous_time = current_time

            turned += speed * elapsed

            msg = Twist()
            msg.angular.z = speed
            self.publisher.publish(msg)

            time.sleep(0.05)

        self.publisher.publish(Twist())
        return True
    
    def cancel_callback(self, goal_handle):
        self.get_logger().info('Received cancel request')
        return CancelResponse.ACCEPT

    def execute_callback(self, goal_handle):

        self.get_logger().info('Goal accepted')

        shape = goal_handle.request.shape
        size = goal_handle.request.size
        try:
            sides, angle = get_shape_geometry(shape)

        except ValueError:
            self.get_logger().error('Invalid shape name')
            goal_handle.abort()

            result = DrawShape.Result()
            result.shape_name = ''
            return result




        feedback = DrawShape.Feedback()

        for i in range(sides):

            if not self.move_distance(size, goal_handle):
                self.publisher.publish(Twist())
                self.get_logger().warning('Goal cancelled')
                goal_handle.canceled()

                result = DrawShape.Result()
                result.shape_name = ''
                return result

            feedback.side_number = i + 1
            feedback.percent_complete = ((i + 1) / sides) * 100
            goal_handle.publish_feedback(feedback)

            if not self.turn_angle(
                angle,
                goal_handle
            ):
                self.publisher.publish(Twist())
                self.get_logger().warning('Goal cancelled')
                goal_handle.canceled()

                result = DrawShape.Result()
                result.shape_name = ''
                return result

        goal_handle.succeed()
        msg=String()
        msg.data=shape
        self.shape_publisher.publish(msg)

        result = DrawShape.Result()
        result.shape_name = shape

        self.get_logger().info('Shape completed')

        return result


def main(args=None):

    rclpy.init(args=args)

    node = ShapeServer()

    executor = MultiThreadedExecutor()
    executor.add_node(node)

    try:
        executor.spin()
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()