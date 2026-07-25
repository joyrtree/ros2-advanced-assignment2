#!/usr/bin/env python3

import math

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32MultiArray


class Matrix2DListener(Node):
    """
    /matrix_2d Topic으로 flatten된 배열을 받아
    행과 열 정보를 이용해 이중 리스트로 복원하고,
    전체 원소의 통계량을 계산하는 노드이다.
    """

    def __init__(self):
        super().__init__('matrix2d_listener')

        self.subscription = self.create_subscription(
            Int32MultiArray,
            '/matrix_2d',
            self.listener_callback,
            10
        )

    def listener_callback(self, msg):
        # flatten된 배열을 일반 Python 리스트로 변환한다.
        flattened_matrix = list(msg.data)

        # Talker가 layout에 넣어 준 행과 열 크기를 읽는다.
        if len(msg.layout.dim) < 2:
            self.get_logger().info(
                'Invalid matrix layout: row and col information is missing'
            )
            return

        row = msg.layout.dim[0].size
        col = msg.layout.dim[1].size

        # 전달된 데이터 개수가 row x col과 일치하는지 검사한다.
        if row * col != len(flattened_matrix):
            self.get_logger().info(
                'Invalid matrix data: size does not match row x col'
            )
            return

        # flatten된 배열을 다시 이중 리스트로 복원한다.
        # 예: [1, 2, 3, 4], row=2, col=2
        #     → [[1, 2], [3, 4]]
        matrix2d = [
            flattened_matrix[index * col:(index + 1) * col]
            for index in range(row)
        ]

        self.get_logger().info(f'Subscribed: {matrix2d}')

        if len(flattened_matrix) == 0:
            self.get_logger().info('Empty array')
            return

        # 2차원 배열의 모든 원소를 기준으로 통계량을 계산한다.
        total = sum(flattened_matrix)
        average = total / len(flattened_matrix)

        variance = sum(
            (value - average) ** 2
            for value in flattened_matrix
        ) / len(flattened_matrix)

        standard_deviation = math.sqrt(variance)

        self.get_logger().info(f'Row: {row}')
        self.get_logger().info(f'Col: {col}')
        self.get_logger().info(f'Sum: {total}')
        self.get_logger().info(f'Mean: {average:.4f}')
        self.get_logger().info(f'Variance: {variance:.4f}')
        self.get_logger().info(
            f'Standard Deviation: {standard_deviation:.4f}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = Matrix2DListener()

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

