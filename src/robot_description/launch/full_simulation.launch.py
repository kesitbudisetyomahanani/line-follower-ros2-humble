import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    pkg_robot = get_package_share_directory("robot_description")

    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_robot, "launch", "gazebo.launch.py")
        )
    )

    sensor_node = Node(
        package="line_sensor_reader",
        executable="sensor_reader",
        parameters=[{"use_sim_time": True}],
        output="screen"
    )

    controller_node = Node(
        package="line_follower_controller",
        executable="controller",
        parameters=[{"use_sim_time": True}],
        output="screen"
    )

    delayed_nodes = TimerAction(
        period=4.0,
        actions=[sensor_node, controller_node]
    )

    return LaunchDescription([
        gazebo_launch,
        delayed_nodes
    ])
