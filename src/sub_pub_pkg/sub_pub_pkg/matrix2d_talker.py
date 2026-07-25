#!/usr/bin/env python3

import random

import rclpy
from rclpy.node import Node

# Int32MultiArray는 실제 정수 배열을 전송한다.
# MultiArrayDimension은 2차원 배열의 행과 열 크기를 함께 기록한다.
from std_msgs.msg import Int32MultiArray, MultiArrayDimension


class Matrix2DTalker(Node):
    """
    1초마다 랜덤한 행과 열 크기의 2차원 배열을 만들고,
    배열을 1차원으로 flatten하여 /matrix_2d Topic으로 보내는 노드이다.
    """

    def __init__(self):
        super().__init__('matrix2d_talker')

        self.publisher_ = self.create_publisher(
            Int32MultiArray,
            '/matrix_2d',
            10
        )

        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        # 행 개수와 열 개수를 각각 1 이상 100 이하로 정한다.
        row = random.randint(1, 100)
        col = random.randint(1, 100)

        # row x col 크기의 이중 리스트를 만든다.
        # 각 원소는 1 이상 100 이하의 랜덤 정수이다.
        matrix2d = [
            [random.randint(1, 100) for _ in range(col)]
            for _ in range(row)
        ]

        # 이중 리스트를 하나의 1차원 리스트로 펼친다.
        # 예: [[1, 2], [3, 4]] → [1, 2, 3, 4]
        flattened_matrix = [
            value
            for one_row in matrix2d
            for value in one_row
        ]

        msg = Int32MultiArray()

        # Listener가 다시 2차원 배열로 복원할 수 있도록
        # 행과 열 크기를 layout 정보에 저장한다.
        row_dimension = MultiArrayDimension()
        row_dimension.label = 'row'
        row_dimension.size = row
        row_dimension.stride = row * col

        col_dimension = MultiArrayDimension()
        col_dimension.label = 'col'
        col_dimension.size = col
        col_dimension.stride = col

        msg.layout.dim = [row_dimension, col_dimension]
        msg.layout.data_offset = 0

        # 실제 전송 데이터는 flatten된 1차원 리스트이다.
        msg.data = flattened_matrix

        self.publisher_.publish(msg)

        # 과제에서는 배열을 출력하도록 했으므로
        # 사람이 알아보기 쉬운 원래의 이중 리스트 형태로 출력한다.
        self.get_logger().info(f'Published: {matrix2d}')


def main(args=None):
    rclpy.init(args=args)
    node = Matrix2DTalker()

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

