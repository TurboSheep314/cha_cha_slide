import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image

class HandCameraListener(Node):
    def __init__(self):
        super().__init__('hand_camera_listener')
        self.sub = self.create_subscription(
            Image,                      # message type
            '/spot/camera/hand/color/image',  # topic name (placeholder)
            self.on_image,              # callback run for each message
            10                          # queue size
        )

    def on_image(self, msg: Image):
        self.get_logger().info(
            f'Got frame {msg.width}x{msg.height}, encoding={msg.encoding}'
        )

def main():
    rclpy.init()
    node = HandCameraListener()
    try:
        rclpy.spin(node)                # keeps the node alive and calls the callback
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
