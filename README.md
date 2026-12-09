# Line Follower Robot Simulation — ROS 2 Humble

Proyek simulasi robot **Line Follower** menggunakan ROS 2 Humble dan Gazebo. Robot dirancang untuk mengikuti jalur berdasarkan pembacaan lima sensor inframerah (IR) yang diproses oleh node pembaca sensor dan diteruskan ke node controller.

## Fitur

- Model robot line follower menggunakan URDF.
- Simulasi lingkungan lintasan menggunakan Gazebo.
- Lima sensor IR untuk mendeteksi posisi garis.
- Node pembaca sensor untuk mengolah data sensor.
- Node controller untuk mengatur pergerakan robot.
- Integrasi ROS 2 dan Gazebo melalui bridge.

## Teknologi

- Ubuntu
- ROS 2 Humble
- Gazebo Sim
- Python
- URDF
- `ros_gz`

## Struktur Repository

```text
line-follower-ros2-humble/
├── src/
│   ├── line_follower_controller/
│   │   ├── line_follower_controller/
│   │   ├── resource/
│   │   ├── test/
│   │   ├── package.xml
│   │   └── setup.py
│   │
│   ├── line_sensor_reader/
│   │   ├── line_sensor_reader/
│   │   ├── resource/
│   │   ├── test/
│   │   ├── package.xml
│   │   └── setup.py
│   │
│   └── robot_description/
│       ├── launch/
│       ├── urdf/
│       ├── worlds/
│       ├── package.xml
│       └── CMakeLists.txt
│
├── .gitignore
└── README.md
