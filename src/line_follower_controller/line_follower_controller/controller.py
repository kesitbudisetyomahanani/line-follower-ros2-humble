import math, rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry

def norm_angle(a):
    while a > math.pi: a -= 2.0 * math.pi
    while a < -math.pi: a += 2.0 * math.pi
    return a

class NewTrackController(Node):
    def __init__(self):
        super().__init__('line_follower_controller')
        self.create_subscription(Float32, '/line_position', self.position_callback, 10)
        self.create_subscription(Odometry, '/odom', self.odom_callback, 10)
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.x = self.y = self.yaw = 0.0
        self.finished = False
        self.finish_enter_frames = 0
        self.forward_speed = 0.09
        self.kp, self.kd, self.max_turn_speed = 1.45, 0.35, 2.2
        self.last_error = self.last_turn = 0.0
        self.lost_frames = self.step_count = 0
        self.lost_start_yaw = 0.0
        self.locked_dir = 0.0
        self.c1_x, self.c1_y = 2.81, -0.05
        self.fin_x, self.fin_y = 2.81, 2.25

    def odom_callback(self, msg):
        self.x = msg.pose.pose.position.x
        self.y = msg.pose.pose.position.y
        q = msg.pose.pose.orientation
        self.yaw = math.atan2(2.0 * (q.w * q.z + q.x * q.y), 1.0 - 2.0 * (q.y * q.y + q.z * q.z))

    def position_callback(self, msg):
        pos, cmd = msg.data, Twist()
        self.step_count += 1

        if self.step_count % 25 == 0:
            print(f'POS={pos:.1f} X={self.x:.2f} Y={self.y:.2f} YAW={self.yaw:.2f}', flush=True)

        if self.finished:
            self.publisher.publish(cmd); return

        # Kotak FINISH di pojok seberang dari START (X > 2.0, Y > 1.55)
        if self.finish_enter_frames > 0 or (self.x > 2.0 and self.y > 1.55 and pos == 98.0):
            self.finish_enter_frames += 1
            if self.finish_enter_frames <= 48:
                # Maju sedikit agar posisi robot berada tepat di tengah kotak FINISH
                cmd.linear.x = 0.08
                cmd.angular.z = 0.0
                self.publisher.publish(cmd); return
            if not self.finished:
                self.finished = True
                print(f'=== SAMPAI FINISH DI X={self.x:.2f} Y={self.y:.2f} ===', flush=True)
            self.publisher.publish(Twist()); return

        if pos == 99.0:
            if self.lost_frames == 0:
                self.lost_start_yaw = self.yaw
                if math.hypot(self.x - self.c1_x, self.y - self.c1_y) < 0.35:
                    self.locked_dir = 1.0
                elif 1.85 < self.x < 2.15 and 0.95 < self.y < 1.25:
                    # Sudut masuk kotak ke-1 (naik ke atas): wajib belok KIRI (+1.0)
                    self.locked_dir = 1.0
                elif 1.15 < self.x < 1.50 and self.y < 1.45:
                    # Sudut masuk kotak ke-2 (lekukan U bawah): wajib belok KANAN (-1.0)
                    self.locked_dir = -1.0
                elif self.x < 0.75 and self.y > 1.35:
                    # Sudut 1 (X >= 0.38): belok KIRI (+1.0) naik ke puncak kotak ke-3
                    # Sudut 2 di puncak (X < 0.38): belok KANAN (-1.0) keluar ke lengkungan FINISH
                    self.locked_dir = 1.0 if self.x >= 0.38 else -1.0
                else:
                    self.locked_dir = 1.0 if self.last_turn >= 0 else -1.0
            self.lost_frames += 1

            max_rot = 1.48
            turned = abs(norm_angle(self.yaw - self.lost_start_yaw))
            if turned < max_rot:
                cmd.linear.x = 0.0
                cmd.angular.z = 1.05 * self.locked_dir
            else:
                cmd.linear.x = 0.05
                cmd.angular.z = 0.0
        else:
            self.lost_frames = 0
            if pos == 98.0:
                cmd.linear.x = 0.085
                if self.x > 2.0 and 0.45 < self.y < 1.25:
                    cmd.angular.z = -0.30
                else:
                    cmd.angular.z = 0.0
            else:
                turn = max(-self.max_turn_speed, min(self.max_turn_speed, -(self.kp * pos + self.kd * (pos - self.last_error))))
                if abs(pos) >= 1.4:
                    cmd.linear.x = 0.02
                else:
                    cmd.linear.x = self.forward_speed * max(0.35, 1.0 - 0.45 * abs(pos))
                cmd.angular.z = turn
                self.last_error = pos
                if abs(turn) > 0.05: self.last_turn = turn

        self.publisher.publish(cmd)

def main(args=None):
    rclpy.init(args=args)
    node = NewTrackController()
    try: rclpy.spin(node)
    except KeyboardInterrupt: pass
    node.destroy_node(); rclpy.shutdown()

if __name__ == '__main__': main()
