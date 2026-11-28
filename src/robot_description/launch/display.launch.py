
import os

from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():

    # Mengambil lokasi package robot_description
    package_path = get_package_share_directory('robot_description')

    # Mengambil file URDF robot
    urdf_path = os.path.join(
        package_path,
        'urdf',
        'line_follower.urdf'
    )

    # Membaca isi file URDF
    with open(urdf_path, 'r') as file:
        robot_description = file.read()

    # Menjalankan robot_state_publisher
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{
            'robot_description': robot_description
        }],
        output='screen'
    )

    # Menjalankan joint_state_publisher GUI
    joint_state_publisher = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        output='screen'
    )

    # Menjalankan RViz
    rviz = Node(
        package='rviz2',
        executable='rviz2',
        output='screen'
    )

    return LaunchDescription([
        robot_state_publisher,
        joint_state_publisher,
        rviz
    ])
