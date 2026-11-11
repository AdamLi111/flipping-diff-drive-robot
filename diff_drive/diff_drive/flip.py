from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
import rclpy
from rclpy.node import Node
from rclpy.time import Time


class Flip(Node):
    """Alternate the robot's direction on a fixed period so that it flips each time."""

    def __init__(self) -> None:
        super().__init__('flip')
        # declare parameters
        self.declare_parameter('speed', 3.0)
        self.declare_parameter('period', 2.0)
        self.declare_parameter('frequency', 50.0)
        self._speed = self.get_parameter('speed').get_parameter_value().double_value
        self._period = self.get_parameter('period').get_parameter_value().double_value
        frequency = self.get_parameter('frequency').get_parameter_value().double_value

        # create publisher and subscriber
        self._pub = self.create_publisher(Twist, 
                                          'cmd_vel', 
                                          10)
        self._odom_sub = self.create_subscription(Odometry, 
                                                  'odom', 
                                                  self._odom_callback, 10)

        # timer
        self._start: Time | None = None
        self._timer = self.create_timer(1.0 / frequency, 
                                        self._timer_callback)

    def _odom_callback(self, _msg: Odometry) -> None:
        """Start the motion once the robot's odometry shows that it exists."""
        if self._start is None:
            self._start = self.get_clock().now()
            self.get_logger().info(
                f'Robot flipping at {self._speed} m/s every {self._period} s')

    def _timer_callback(self) -> None:
        """Publish the velocity for the current leg of the motion."""
        if self._start is None:
            return
        elapsed = (self.get_clock().now() - self._start).nanoseconds * 1e-9
        # Leg 0 lasts half a period; every leg after that lasts a full period
        if elapsed < self._period / 2:
            leg = 0
        else:
            leg = 1 + int((elapsed - self._period / 2) // self._period)

        cmd = Twist()
        cmd.linear.x = self._speed if leg % 2 == 0 else -self._speed
        # angular.z stays 0: both wheels always move with the same velocity
        self._pub.publish(cmd)


def main(args: list[str] | None = None) -> None:
    """Run the flip node."""
    rclpy.init(args=args)
    node = Flip()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
