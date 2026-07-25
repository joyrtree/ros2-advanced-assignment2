#!/usr/bin/env python3

# math는 제곱근을 계산할 때 사용한다.
# 과제에서 numpy와 같은 과학 계산 라이브러리는 사용할 수 없고,
# math 라이브러리만 사용할 수 있다고 명시하였다.
import math

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32MultiArray


class Matrix1DListener(Node):
    """
    /matrix_1d Topic으로 전달되는 1차원 정수 배열을 구독하고,
    배열의 합, 평균, 분산, 표준편차를 계산하는 Subscriber 노드이다.
    """

    def __init__(self):
        # ROS2 내부 노드 이름을 matrix1d_listener로 설정한다.
        super().__init__('matrix1d_listener')

        # /matrix_1d Topic을 Int32MultiArray 타입으로 구독한다.
        # 메시지가 도착하면 listener_callback 함수가 자동으로 실행된다.
        self.subscription = self.create_subscription(
            Int32MultiArray,
            '/matrix_1d',
            self.listener_callback,
            10
        )

    def listener_callback(self, msg):
        # msg.data는 ROS2 배열 데이터이므로 일반 Python 리스트로 변환한다.
        matrix = list(msg.data)

        # 과제에서 지정한 출력 시작 문구인 Subscribed:를 사용한다.
        self.get_logger().info(f'Subscribed: {matrix}')

        # 문제에서 배열의 길이는 최소 1이므로 일반적으로 빈 배열은 들어오지 않는다.
        # 그래도 안전하게 빈 배열인지 확인한다.
        if len(matrix) == 0:
            self.get_logger().info('Empty array')
            return

        # 배열의 모든 원소를 더한다.
        total = sum(matrix)

        # 평균 = 전체 합 / 원소 개수
        average = total / len(matrix)

        # 분산:
        # 각 원소에서 평균을 뺀 값을 제곱하여 모두 더하고,
        # 전체 원소 개수로 나눈다.
        # 과제에 표본분산 여부가 없으므로 모집단 분산으로 계산한다.
        variance = sum(
            (value - average) ** 2
            for value in matrix
        ) / len(matrix)

        # 표준편차 = 분산의 제곱근
        standard_deviation = math.sqrt(variance)

        # 과제에서 통계 출력 문구는 정확히 지정하지 않았으므로
        # 각 통계량의 이름을 알아보기 쉽게 출력한다.
        self.get_logger().info(f'Sum: {total}')
        self.get_logger().info(f'Mean: {average:.4f}')
        self.get_logger().info(f'Variance: {variance:.4f}')
        self.get_logger().info(
            f'Standard Deviation: {standard_deviation:.4f}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = Matrix1DListener()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
