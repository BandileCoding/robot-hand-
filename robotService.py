import rclpy
from rclpy.node import Node
from my_package.srv import SendNumber


class RobotService(Node):
    def __init__(self):
        super().__init__('robot_move_server')
        self.srv = self.create_service(
            SendNumber,
            'send_number',
            self.send_number_callback
        )
        self.get_logger().info('Server ready to receive numbers...')

    def send_number_callback(self, request, response):
        self.get_logger().info(f'Received value: {request.value}')

        def switch(value):
            match value:
                case 1: 
                    return self.get_logger().info("Thumb has moved")
                case 2: 
                    return self.get_logger().info("Pointer has moved")
                case 3:
                    return self.get_logger().info("Pointer has middle")
                case 4:
                    return self.get_logger().info("Pointer has ring")
                case 5:
                    return self.get_logger().info("Pointer has pinky")
                
                

        response.success = True
        return response


def main(args=None):
    rclpy.init(args=args)
    node = RobotService()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
