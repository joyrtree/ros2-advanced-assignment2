#!/usr/bin/env python3

import random

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Talker3(Node):
    """
    1초마다 0 이상 100 이하의 랜덤 정수 N을 만들고,
    'Now data is N' 문자열을 /topic2로 보내는 노드이다.
    """

    def __init__(self):
        super().__init__('talker3')

        self.publisher_ = self.create_publisher(
            String,
            '/topic2',
            10
        )

        self.timer = self.create_timer(1.0, self.timer_callback)

        # 지금까지 publish한 횟수를 저장한다.
        self.publish_count = 0

        # 100번 publish를 완료했는지 main 함수에 알려 주는 변수이다.
        self.finished = False

    def timer_callback(self):
        # 0 이상 100 이하의 랜덤 정수 N을 만든다.
        n = random.randint(0, 100)

        # 과제에서 지정한 형식의 문자열을 만든다.
        text = f'Now data is {n}'

        msg = String()
        msg.data = text

        self.publisher_.publish(msg)

        # 문자열 앞뒤에 작은따옴표가 보이도록 출력한다.
        self.get_logger().info(f"Published: '{text}'")

        self.publish_count += 1

        # 과제의 '100 이후 종료'를 100번 publish 후 종료로 해석하였다.
        if self.publish_count >= 100:
            self.timer.cancel()
            self.finished = True


def main(args=None):
    rclpy.init(args=args)
    node = Talker3()

    try:
        # finished가 False인 동안 한 번씩 ROS2 callback을 처리한다.
        while rclpy.ok() and not node.finished:
            rclpy.spin_once(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()

