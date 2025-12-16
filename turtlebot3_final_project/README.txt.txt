CSCI 4551 Final Project README
Conner Brown, Kieran Brown, Ryan Erickson

A simple simulation utilizing ROS2's SLAM toolbox, nav2 pathfinding algorithm, and gazebo
Has a robot traverse a gazebo cityscape, going from location A to location B.

To run:
Open 4 terminals. In each terminal, after running bash and cd-ing into your workspace, run
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
export TURTLEBOT3_MODEL=burger

After which, you will the following commands 
Terminal 1:
ros2 launch turtlebot3_final_project city_gazebo.launch.py //leave running
Terminal 2:
ros2 launch slam_toolbox online_async_launch.py use_sim_time:=True
ros2 node list | grep slam //verify slam is running
Terminal 3:
ros2 launch turtlebot3_navigation2 navigation2.launch.py use_sim_time:=True
Terminal 4:
rviz2

In rviz2, 
select global options, fixed frame, drop down menu select map
for TF, RobotModel, LaserScan, Map, and Path: click Add->add
select toolbar->2D pose estimate, click on robot, drag arrow in direction the robot faces, release
select toolbar-> nav2 goal, click on a road, drag arrow, release 

Optional: 
in separate terminal, run 
ros2 run turtlebot3_teleop teleop_keyboard
to drive around roads and buildings, constructing the map as you move