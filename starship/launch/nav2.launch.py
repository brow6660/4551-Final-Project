from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():

    pkg_share = get_package_share_directory('starship')
    params_file = os.path.join(pkg_share, 'config', 'nav2_params.yaml')

    common_params = [
        params_file,
        {'use_sim_time': True}
    ]

    return LaunchDescription([

        # -------------------------
        # Controller Server
        # -------------------------
        Node(
            package='nav2_controller',
            executable='controller_server',
            name='controller_server',
            output='screen',
            parameters=common_params
        ),

        # -------------------------
        # Planner Server (NavFn A*)
        # -------------------------
        Node(
            package='nav2_planner',
            executable='planner_server',
            name='planner_server',
            output='screen',
            parameters=common_params
        ),

        # -------------------------
        # Behavior Tree Navigator
        # -------------------------
        Node(
            package='nav2_bt_navigator',
            executable='bt_navigator',
            name='bt_navigator',
            output='screen',
            parameters=common_params
        ),

        # -------------------------
        # Behavior Server (backup, spin, etc.)
        # -------------------------
        Node(
            package='nav2_behaviors',
            executable='behavior_server',
            name='behavior_server',
            output='screen',
            parameters=common_params
        ),

        # -------------------------
        # Lifecycle Manager
        # -------------------------
        Node(
            package='nav2_lifecycle_manager',
            executable='lifecycle_manager',
            name='lifecycle_manager',
            output='screen',
            parameters=[{
                'use_sim_time': True,
                'autostart': True,
                'node_names': [
                    'controller_server',
                    'planner_server',
                    'bt_navigator',
                    'behavior_server'
                ]
            }]
        )
    ])
