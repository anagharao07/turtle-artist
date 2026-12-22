from launch import LaunchDescription
from launch.actions import ExecuteProcess, TimerAction, DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():

    return LaunchDescription([

        DeclareLaunchArgument(
            'linear_speed',
            default_value='2.0',
            description='Default linear speed'
        ),

        Node(
            package='turtlesim',
            executable='turtlesim_node',
            output='screen'
        ),

        TimerAction(
            period=2.0,
            actions=[
                ExecuteProcess(
                    cmd=[
                        'ros2', 'service', 'call',
                        '/spawn',
                        'turtlesim/srv/Spawn',
                        '{x: 2.0, y: 2.0, theta: 0.0, name: turtle2}'
                    ],
                    output='screen'
                )
            ]
        ),

        Node(
            package='turtle_artist',
            executable='shape_server',
            parameters=[
                PathJoinSubstitution([
                    FindPackageShare('turtle_artist'),
                    'config',
                    'params.yaml'
                ]),
                {
                    'linear_speed': ParameterValue(
                        LaunchConfiguration('linear_speed'),
                        value_type=float
                    )
                }
            ],
            output='screen'
        ),

        Node(
            package='turtle_artist',
            executable='stats_node',
            output='screen'
        ),

        Node(
            package='turtle_artist',
            executable='tf2_broadcaster',
            output='screen'
        ),

        Node(
            package='turtle_artist',
            executable='tf2_follower',
            output='screen'
        ),

    ])