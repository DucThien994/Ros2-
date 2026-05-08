import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
import xacro

def generate_launch_description():
    # Cấu hình tham số thời gian mô phỏng
    use_sim_time = LaunchConfiguration('use_sim_time', default='false')

    # Lấy đường dẫn tuyệt đối đến file xacro
    pkg_path = os.path.join(get_package_share_directory('amr_sim'))
    xacro_file = os.path.join(pkg_path, 'urdf', 'robot.urdf.xacro')
    
    # Xử lý file xacro thành URDF XML
    robot_description_config = xacro.process_file(xacro_file)
    robot_desc = robot_description_config.toxml()

    # Node 1: Robot State Publisher
    node_robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_desc, 'use_sim_time': use_sim_time}]
    )

    # Node 2: Joint State Publisher GUI (Để xoay bánh xe thử nghiệm)
    node_joint_state_publisher_gui = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        output='screen'
    )

    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='false', description='Use sim time'),
        node_robot_state_publisher,
        node_joint_state_publisher_gui
    ])