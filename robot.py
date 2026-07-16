import rclpy
from rclpy.node import Node
from my_package.srv import SendNumber


class RobotMove(Node):
    def __init__(self):
        super().__init__('robotMove')
        self.client = self.create_client(SendNumber,"send_number")

        while not self.client.wait_for_service(timeout_sec = 1):
            self.get_logger().info("Waiting for service")

    def send_number(self, value: float):
        req = SendNumber.Request()
        req.value = value
        future = self.client.call_async(req)
        return future
    


def main(args = None):
    rclpy.init(args = args)

    node = RobotMove()
    future = node.send_number(42.0)

    rclpy.spin_until_future_complete(node, future)
    node.get_logger().info(f'Response: {future.result()}')

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
