# Line Follower Robot – ROS 2 Humble

## Deskripsi Proyek

Proyek ini merupakan simulasi robot line follower menggunakan ROS 2 Humble dan Gazebo Sim. Robot dirancang untuk mengikuti lintasan dengan memanfaatkan lima sensor IR sebagai pendeteksi garis. Data sensor diproses oleh sistem kontrol untuk mengatur arah dan pergerakan robot agar dapat mengikuti lintasan.

## Teknologi yang Digunakan

- Ubuntu 22.04
- ROS 2 Humble
- Gazebo Sim 6
- Python
- URDF
- ROS-Gazebo Bridge

## Anggota Kelompok

| No. | Nama | NIM |
|---|---|---|
| 1 | Dewi Yulia Putri | 25/565271/PA/23838 |
| 2 | Kesit Budi Setyo Mahanani | 25/557574/PA/23426 |
| 3 | Amanda Rafida Al-Azizah | 25/557395/PA/23416 |
| 4 | Michelle Gabriella R. Zain | 25/564095/PA/23742 |
| 5 | Fika Alifia Nurtsani | 25/565446/PA/23848 |

## Pembagian Tugas

| Anggota | Kontribusi |
|---|---|
| Setyo | Perancangan dan pembuatan model robot menggunakan URDF |
| Fika | Perancangan lintasan serta pengembangan algoritma dan controller line follower |
| Amara | Konfigurasi Gazebo launch, sensor plugins, dan ROS 2 bridge |
| Misel | Perancangan dan pembuatan world atau lingkungan simulasi Gazebo |
| Dewi | Pengembangan sistem pembacaan dan pengolahan data lima sensor IR untuk mendukung deteksi serta pelacakan garis |
| Misel, Dewi, Fika | Integrasi sistem, pengujian simulasi, dan debugging |

## Instalasi dan Menjalankan Simulasi

### 1. Clone Repository

```bash
git clone https://github.com/kesitbudisetyomahanani/line-follower-ros2-humble.git
```

### 2. Masuk ke Folder Proyek

```bash
cd line-follower-ros2-humble
```

### 3. Install Dependencies

```bash
sudo apt update
sudo apt install ros-humble-ros-gz-sim ros-humble-ros-gz-bridge
```

### 4. Build Workspace

```bash
source /opt/ros/humble/setup.bash
colcon build --symlink-install
```

### 5. Jalankan Simulasi

```bash
source install/setup.bash
ros2 launch robot_description full_simulation.launch.py
```

Setelah launch dijalankan, simulasi Gazebo akan terbuka dan robot menjalankan sistem line follower.

## Struktur Proyek

```text
line-follower-ros2-humble/
├── line_follower_controller/
├── line_sensor_reader/
├── src/
│   └── robot_description/
│       ├── launch/
│       │   ├── display.launch.py
│       │   └── gazebo.launch.py
│       ├── urdf/
│       │   └── line_follower.urdf
│       └── worlds/
│           ├── lintasan.png
│           └── track.world
├── README.md
└── .gitignore
```

## Alur Kerja Sistem

1. Robot dijalankan di lingkungan simulasi Gazebo.
2. Lima sensor IR mendeteksi garis pada lintasan.
3. Data sensor diproses untuk menentukan posisi garis.
4. Controller menentukan arah dan kecepatan gerak robot.
5. Robot mengikuti lintasan berdasarkan hasil pembacaan sensor.

## Hasil Pengujian

Pengujian dilakukan dengan menjalankan simulasi robot pada Gazebo menggunakan ROS 2 Humble.

Berdasarkan pengujian integrasi, robot berhasil mengikuti lintasan dari START hingga FINISH tanpa keluar dari jalur.

## Video Demo

Video demonstrasi simulasi robot Line Follower menggunakan ROS 2 Humble dan Gazebo Sim dapat ditonton melalui tautan berikut:

[▶️ Tonton Video Demo Kelompok 5](https://youtu.be/EshhPRFI05U)

## Lisensi

Proyek ini dibuat untuk keperluan pembelajaran dan tugas kelompok Robotika.
