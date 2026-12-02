import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import Float32


class SensorReader(Node):

    def __init__(self):
        super().__init__('sensor_reader')

        self.threshold = 20
        self.sensor_values = {i: None for i in range(1, 6)}

        self.position_pub = self.create_publisher(
            Float32, '/line_position', 10
        )

        for i in range(1, 6):
            self.create_subscription(
                Image,
                f'/ir_sensor_{i}',
                lambda msg, sensor_id=i:
                    self.sensor_callback(msg, sensor_id),
                10
            )

        self.timer = self.create_timer(0.05, self.process_sensors)
        self.get_logger().info('Sensor reader siap!')

    def sensor_callback(self, msg, sensor_id):
        if len(msg.data) > 0:
            self.sensor_values[sensor_id] = msg.data[0]

    def process_sensors(self):
        if any(v is None for v in self.sensor_values.values()):
            return

        detected = [
            i for i in range(1, 6)
            if self.sensor_values[i] <= self.threshold
        ]

        if not detected:
            position = 99.0
            status = 'LOST'
        elif len(detected) == 5:
            position = 98.0
            status = 'ALL_LINE'
        else:
            center = sum(detected) / len(detected)
            position = center - 3.0
            status = 'TRACKING'

        msg = Float32()
        msg.data = float(position)
        self.position_pub.publish(msg)

        self.get_logger().info(
            f'Position: {status} | Published: {position:.2f}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = SensorReader()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
