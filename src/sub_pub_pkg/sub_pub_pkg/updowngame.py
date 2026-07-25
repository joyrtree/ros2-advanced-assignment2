#!/usr/bin/env python3

import random

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class UpDownGame(Node):
    """
    1 이상 100 이하의 랜덤 정답을 만들고,
    user_question Topic으로 사용자의 추측값을 받는 게임 노드이다.
    """

    def __init__(self):
        super().__init__('updowngame')

        # 1 이상 100 이하의 랜덤 정답을 한 번만 만든다.
        self.answer = random.randint(1, 100)

        # 유효한 게임 시도 횟수이다.
        self.attempt_count = 0

        # 게임이 끝났는지 main 함수에 알려 주는 변수이다.
        self.finished = False

        # user_question Topic에서 Int32 메시지를 기다린다.
        self.subscription = self.create_subscription(
            Int32,
            'user_question',
            self.question_callback,
            10
        )

    def question_callback(self, msg):
        # 게임이 이미 끝난 경우 추가 입력을 처리하지 않는다.
        if self.finished:
            return

        # 사용자가 보낸 정수를 가져온다.
        user_value = msg.data

        # 범위를 벗어난 값은 시도 횟수에 포함하지 않는다.
        if user_value <= 0 or user_value >= 101:
            self.get_logger().info(
                'wrong value, correct range: 1~100'
            )
            return

        # 1~100 범위의 정상 입력만 시도 횟수를 1 증가시킨다.
        self.attempt_count += 1

        # 정답을 맞힌 경우 WIN을 출력하고 게임을 끝낸다.
        if user_value == self.answer:
            self.get_logger().info('WIN')
            self.finished = True
            return

        # 과제 문구를 그대로 적용한다.
        # 입력값이 answer보다 낮으면 down을 출력한다.
        if user_value < self.answer:
            self.get_logger().info('down')

        # 입력값이 answer보다 높으면 up을 출력한다.
        else:
            self.get_logger().info('up')

        # 정답을 맞히지 못한 상태에서 유효한 입력이 5회가 되면
        # FAILED를 출력하고 게임을 끝낸다.
        if self.attempt_count >= 5:
            self.get_logger().info('FAILED')
            self.finished = True


def main(args=None):
    rclpy.init(args=args)
    node = UpDownGame()

    try:
        # 게임이 끝날 때까지 한 번씩 Callback을 처리한다.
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
