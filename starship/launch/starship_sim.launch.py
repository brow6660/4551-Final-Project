from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():

    pkg_starship = get_package_share_directory('starship')

    world_path = os.path.join(pkg_starship, 'worlds', 'testcity.sdf')
    rviz_config = os.path.join(pkg_starship, 'config', 'starship_nav_follow.rviz')
    slam_params = os.path.join(pkg_starship, 'config', 'slam_params.yaml')
    urdf_path = os.path.join(pkg_starship, 'urdf', 'starship.urdf')

    print(f"Using URDF file: {urdf_path}, exists: {os.path.exists(urdf_path)}")

    # -------------------------------
    # Gazebo
    # -------------------------------
    gz_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('ros_gz_sim'),
                'launch',
                'gz_sim.launch.py'
            )
        ),
        launch_arguments={'gz_args': f'-r {world_path}'}.items()
    )

    # -------------------------------
    # Robot State Publisher
    # -------------------------------
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{
            'robot_description': open(urdf_path).read(),
            'use_sim_time': True
        }]
    )

    # -------------------------------
    # Spawn Robot
    # -------------------------------
    spawn_robot = Node(
        package='ros_gz_sim',
        executable='create',
        name='starship_node',
        arguments=[
            '-name', 'starship',
            '-file', urdf_path,
            '-x', '1.0',
            '-y', '0',
            '-z', '0.06'
            
        ],
        output='screen'
    )
    
    #diff_drive = Node(
    #    package='starship',
    #    executable='diff_drive',
    #    output='screen'
    #)



    map_to_odom = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        arguments=['0','0','0','0','0','0','map','odom'],
    )

    # -------------------------------
    # SLAM Toolbox (delayed)
    # -------------------------------
    slam_toolbox = TimerAction(
        period=10.0,
        actions=[
            Node(
                package='slam_toolbox',
                executable='sync_slam_toolbox_node',
                name='slam_toolbox',
                output='screen',
                parameters=[slam_params, {'use_sim_time': True}]
            )
        ]
    )

    # -------------------------------
    # Nav2 (manual bringup, delayed)
    # -------------------------------
    nav2_launch = TimerAction(
        period=3.0,
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(
                        get_package_share_directory('starship'),
                        'launch',
                        'nav2.launch.py'
                    )
                )
            )
        ]
    )

    # -------------------------------
    # RViz
    # -------------------------------
    rviz = Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d', rviz_config],
        output='screen'
    )

    return LaunchDescription([
        gz_launch,
        robot_state_publisher,
        spawn_robot,
        #diff_drive,
        map_to_odom,
        slam_toolbox,
        nav2_launch,
        rviz
    ])
