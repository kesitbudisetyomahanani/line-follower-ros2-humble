import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    pkg_robot = get_package_share_directory("robot_description")
    pkg_ros_gz_sim = get_package_share_directory("ros_gz_sim")

    urdf_path = os.path.join(pkg_robot, "urdf", "line_follower.urdf")
    world_path = os.path.join(pkg_robot, "worlds", "track.world")
    worlds_dir = os.path.join(pkg_robot, "worlds")

    with open(urdf_path, "r") as f:
        robot_description = f.read()

    gz_resource_path = SetEnvironmentVariable(
        name="GZ_SIM_RESOURCE_PATH",
        value=worlds_dir + ":" + os.environ.get("GZ_SIM_RESOURCE_PATH", "")
    )

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_ros_gz_sim, "launch", "gz_sim.launch.py")
        ),
        launch_arguments={"gz_args": f"-r {world_path}"}.items()
    )

    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[{"robot_description": robot_description, "use_sim_time": True}],
        output="screen"
    )

    spawn_robot = Node(
        package="ros_gz_sim",
        executable="create",
        arguments=[
            "-name", "line_follower",
            "-topic", "robot_description",
            "-x", "1.45",
            "-y", "0.85",
            "-z", "0.062",
            "-Y", "3.14159"
        ],
        output="screen"
    )

    bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        arguments=[
            "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock",
            "/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist",
            "/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry",
            "/ir_sensor_1@sensor_msgs/msg/Image[gz.msgs.Image",
            "/ir_sensor_2@sensor_msgs/msg/Image[gz.msgs.Image",
            "/ir_sensor_3@sensor_msgs/msg/Image[gz.msgs.Image",
            "/ir_sensor_4@sensor_msgs/msg/Image[gz.msgs.Image",
            "/ir_sensor_5@sensor_msgs/msg/Image[gz.msgs.Image",
        ],
        output="screen"
    )

    return LaunchDescription([
        gz_resource_path,
        gazebo,
        robot_state_publisher,
        spawn_robot,
        bridge
    ])
