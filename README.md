# Turtle Artist

A ROS 2 Humble project for drawing geometric shapes using action servers, with adjustable linear and angular velocities, live pen colour changes, and Turtle 2 following Turtle 1 using TF2. Includes real-time feedback and goal cancellation.

## Features

- Draws squares and triangles using an action server.
- Adjustable linear and angular velocities.
- Live pen colour changes.
- Turtle 2 follows Turtle 1 using TF2.
- Real-time action feedback.
- Supports action goal cancellation.

## Build Instructions
### Navigate to the project directory
cd turtle-artist
### Source ROS 2 Humble
source /opt/ros/humble/setup.bash
### Install dependencies
rosdep install --from-paths src --ignore-src -r -y
### Build the workspace
colcon build
### Source the workspace
source install/setup.bash
### Start everything with one command
ros2 launch turtle_artist artist.launch.py
## Running the Project
### Send a drawing goal to draw a square of size 2.0
ros2 action send_goal /draw_shape turtle_artist_interfaces/action/DrawShape "{shape: square, size:2.0}"
## Parameter Table
| Parameter | Description | Default value |
|---|---|---:|
| `linear_speed` | Linear velocity of Turtle 1 | `2.0` |
| `angular_speed` | Angular velocity of Turtle 1 | `1.0` |
| `pen_r` | Red component of the pen colour | `255` |
| `pen_g` | Green component of the pen colour | `255` |
| `pen_b` | Blue component of the pen colour | `255` |

### rqt_graph
![rqt graph](rqt_graph.png)

### TF2 Frame Tree
![TF2 frame tree](tf2_tree.png)

## ROS 2 Doctor Output
![ROS2 Doctor report](ros2d1.png)
![ROS2 Doctor report](ros2d2.png)
