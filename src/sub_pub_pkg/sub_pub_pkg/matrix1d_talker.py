#!/usr/bin/env python3

# random은 무작위 정수를 만들기 위해 사용하는 Python 기본 라이브러리이다.
import random

# rclpy는 Python으로 ROS2 노드를 만들 때 사용하는 라이브러리이다.
import rclpy

# Node는 ROS2 노드 클래스를 만들기 위해 사용한다.
from rclpy.node import Node

# Int32MultiArray는 여러 개의 32비트 정수를 배열 형태로 전송하는 메시지 타입이다.
from std_msgs.msg import Int32MultiArray


class Matrix1DTalker(Node):
    """
    1초마다 무작위 길이의 1차원 정수 배열을 생성하여
    /matrix_1d Topic으로 보내는 Publisher 노드이다.
    """

    def __init__(self):
        # ROS2 내부에서 사용할 노드 이름을 matrix1d_talker로 설정한다.
        super().__init__('matrix1d_talker')

        # Int32MultiArray 타입의 메시지를 /matrix_1d Topic으로 보내는
        # Publisher를 만든다.
        # 마지막 숫자 10은 메시지를 임시로 보관하는 Queue 크기이다.
        self.publisher_ = self.create_publisher(
            Int32MultiArray,
            '/matrix_1d',
            10
        )

        # 1.0초마다 timer_callback 함수를 실행한다.
        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        # 배열의 길이 n을 1 이상 100 이하의 랜덤 정수로 만든다.
        n = random.randint(1, 100)

        # 길이가 n인 1차원 리스트를 만든다.
        # 각 원소 역시 1 이상 100 이하의 랜덤 정수이다.
        matrix = [random.randint(1, 100) for _ in range(n)]

        # Topic으로 전송할 Int32MultiArray 메시지 객체를 만든다.
        msg = Int32MultiArray()

        # 생성한 Python 리스트를 메시지의 data에 저장한다.
        msg.data = matrix

        # /matrix_1d Topic으로 메시지를 전송한다.
        self.publisher_.publish(msg)

        # 과제에서 지정한 출력 시작 문구인 Published:를 사용한다.
        self.get_logger().info(f'Published: {matrix}')


def main(args=None):
    # ROS2 Python 통신 기능을 시작한다.
    rclpy.init(args=args)

    # 위에서 만든 노드 객체를 생성한다.
    node = Matrix1DTalker()

    try:
        # Ctrl+C를 누를 때까지 노드를 계속 실행한다.
        rclpy.spin(node)
    except KeyboardInterrupt:
        # 사용자가 Ctrl+C를 누르면 오류 표시 없이 종료한다.
        pass
    finally:
        # 노드를 정리한다.
        node.destroy_node()

        # ROS2 통신 기능을 종료한다.
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
