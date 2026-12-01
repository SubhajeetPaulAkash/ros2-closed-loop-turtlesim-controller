import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class CircleDriver(Node):
    def __init__(self):
        super().__init__('circle_driver')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.timer_callback)  # 10 Hz

        self.v = 1.0      # linear speed (m/s)
        self.omega = 1.0  # angular rate (rad/s), so r = v / omega = 1.0 < 2.77

    def timer_callback(self):
        msg = Twist()
        msg.linear.x = self.v
        msg.angular.z = self.omega
        self.publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = CircleDriver()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()