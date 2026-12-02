
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from geometry_msgs.msg import Twist


class LineFollowerController(Node):

    def __init__(self):
        super().__init__('line_follower_controller')

        self.subscription = self.create_subscription(
            Float32,
            '/line_position',
            self.position_callback,
            10
        )

        self.publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.forward_speed = 0.05
        self.turn_gain = 0.12
        self.max_turn_speed = 0.25

        # Arah pencarian garis terakhir
        self.last_turn = 0.0

        self.get_logger().info('Line follower controller siap!')

    def position_callback(self, msg):
        position = msg.data
        command = Twist()

        if position == 98.0:
            # Semua sensor mendeteksi garis START
            command.linear.x = self.forward_speed
            command.angular.z = 0.0

        elif position == 99.0:
            # Garis hilang: cari kembali ke arah terakhir
            command.linear.x = 0.0
            command.angular.z =-0.5* self.last_turn 

        else:
            # Garis terdeteksi: ikuti posisi garis
            error = position

            turn = -self.turn_gain * error
            turn = max(
                -self.max_turn_speed,
                min(self.max_turn_speed, turn)
            )

            command.linear.x = self.forward_speed
            command.angular.z = turn

            # Simpan arah belok ketika garis bergeser
            if abs(turn) > 0.01:
                self.last_turn = turn

        self.publisher.publish(command)

        self.get_logger().info(
            f'Position: {position:.2f} | '
            f'Linear: {command.linear.x:.2f} | '
            f'Angular: {command.angular.z:.2f}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = LineFollowerController()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        stop = Twist()
        node.publisher.publish(stop)
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

