from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    pkg_share = get_package_share_directory('turtlebot3_final_project')

    world_path = os.path.join(pkg_share, 'worlds', 'city_world.world')

    x = LaunchConfiguration('x')
    y = LaunchConfiguration('y')
    yaw = LaunchConfiguration('yaw')

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory('gazebo_ros'),
                         'launch', 'gazebo.launch.py')
        ),
        launch_arguments={'world': world_path}.items(),
    )

    robot_sdf = os.path.join(
        get_package_share_directory('turtlebot3_gazebo'),
        'models', 'turtlebot3_burger', 'model.sdf'
    )

    spawn_robot = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-entity', 'burger',
            '-file', robot_sdf,
            '-x', x, '-y', y, '-z', '0.01',
            '-Y', yaw
        ],
        output='screen'
    )

    return LaunchDescription([
        DeclareLaunchArgument('x', default_value='-12.0'),
        DeclareLaunchArgument('y', default_value='-12.0'),
        DeclareLaunchArgument('yaw', default_value='0.0'),
        gazebo,
        spawn_robot,
    ])