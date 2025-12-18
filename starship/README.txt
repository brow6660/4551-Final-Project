CSCI 4551 Final Project:
Authors: Ryan Erickson (eric4758@umn.edu), Conner Brown (brow6660@umn.edu), Kieran Brown (brow5859@umn.edu)

Attempt at a simple pathfinding algorithm that, given a published goal location (delivery location) utilizes
SLAM toolbox and nav2 to traverse a mock Gazebo cityscape

Running the simulation:
To run the simulation, open two terminals (minimum)
After ensuring both terminals are properly sourced with ros2 jazzy
Run in terminal #1: 
ros2 launch starship_sim.launch.py 
// leave this terminal running
Switch to terminal #2, as soon as the simulation has finished constructing

Then, in rviz (which should be open at this point)
Go to Add-> and add Path, Map, LaserScan (for topic, type /scan), RobotModel, and TF

Then in the second terminal
ros2 run nav_goal_client
This will send a navigation goal to the simulation
To change the location to move to, you may change the value on line 29 of nav_goal_client.py
