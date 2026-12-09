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
│   ├── line_sensor_reader/
│   └── robot_description/
├── .gitignore
└── README.md
```

## Deskripsi Package

### 1. `robot_description`

Berisi model robot dalam format URDF, konfigurasi lingkungan Gazebo, serta file launch untuk menjalankan simulasi.

### 2. `line_sensor_reader`

Berisi node ROS 2 untuk membaca data dari lima sensor IR dan mengolah informasi posisi garis.

### 3. `line_follower_controller`

Berisi node controller yang memproses informasi sensor untuk mengatur pergerakan robot agar mengikuti lintasan.

## Instalasi dan Menjalankan Simulasi

Pastikan ROS 2 Humble dan Gazebo sudah terpasang pada sistem.

Masuk ke repository:

```bash
cd ~/line-follower-ros2-humble
```

Build package:

```bash
colcon build --symlink-install
```

Source workspace:

```bash
source install/setup.bash
```

Jalankan simulasi:

```bash
ros2 launch robot_description full_simulation.launch.py
```

## Kontribusi Anggota

| Anggota | Kontribusi |
|---|---|
| Setyo | Pembuatan model robot menggunakan URDF |
| Fika | Perancangan lintasan dan controller line follower |
| Amara | Konfigurasi Gazebo launch, sensor plugins, dan ROS 2 bridge |
| Misel | Pembuatan world atau lingkungan simulasi Gazebo |
| Dewi | Pembacaan lima sensor IR, kalibrasi threshold, penentuan posisi garis, dan publikasi data sensor |
| Misel, Dewi, Fika | Integrasi, pengujian, dan debugging proyek |

## Hasil Pengujian

Pengujian dilakukan dengan menjalankan simulasi robot pada Gazebo menggunakan ROS 2 Humble.

Berdasarkan pengujian integrasi, robot berhasil mengikuti lintasan dari START hingga FINISH tanpa keluar dari jalur.

## Lisensi

Proyek ini dibuat untuk keperluan pembelajaran dan tugas kelompok Robotika.
