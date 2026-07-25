#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Calculator(Node):
    """
    cal_request Topic에서 계산 요청 문자열을 받고,
    계산 결과를 cal_result Topic으로 보내는 노드이다.

    입력 예:
    12 + 3
    10 / 4
    """

    def __init__(self):
        super().__init__('calculator')

        # 계산 요청을 받는 Subscriber이다.
        # 'cal_request'는 루트 Namespace에서 /cal_request로 보인다.
        self.subscription = self.create_subscription(
            String,
            'cal_request',
            self.request_callback,
            10
        )

        # 계산 결과를 보내는 Publisher이다.
        self.result_publisher = self.create_publisher(
            String,
            'cal_result',
            10
        )

    def format_number(self, value):
        """
        15.0과 같이 정수 형태인 실수는 15로 출력하고,
        2.5와 같은 값은 2.5로 출력한다.
        """
        if float(value).is_integer():
            return str(int(value))

        return f'{value:.10g}'

    def request_callback(self, msg):
        # 구독한 문자열을 가져온다.
        request = msg.data

        # 과제 조건대로 띄어쓰기를 기준으로 문자열을 나눈다.
        # 예: '12 + 3' → ['12', '+', '3']
        parts = request.split()

        # 정상 형식은 값1, 기호, 값2의 총 3개 부분이다.
        if len(parts) != 3:
            self.get_logger().info(
                "Exception: request format must be "
                "'value1 symbol value2'"
            )
            return

        # 문자열의 실제 순서는 value1, symbol, value2이다.
        value1_text, symbol, value2_text = parts

        # 과제에서 허용한 4개 연산자 이외의 기호는 무시한다.
        if symbol not in ('+', '-', '*', '/'):
            self.get_logger().info(
                f"Exception: unsupported symbol '{symbol}'"
            )
            return

        try:
            # 정수와 소수를 모두 계산할 수 있도록 float로 변환한다.
            value1 = float(value1_text)
            value2 = float(value2_text)
        except ValueError:
            self.get_logger().info(
                'Exception: value1 and value2 must be numbers'
            )
            return

        # 연산자에 따라 result를 계산한다.
        if symbol == '+':
            result = value1 + value2

        elif symbol == '-':
            result = value1 - value2

        elif symbol == '*':
            result = value1 * value2

        else:
            # 0으로 나누면 Python 오류가 발생하므로 별도로 처리한다.
            if value2 == 0:
                self.get_logger().info(
                    'Exception: division by zero'
                )
                return

            result = value1 / value2

        # 출력할 숫자를 보기 좋은 문자열로 변환한다.
        value1_output = self.format_number(value1)
        value2_output = self.format_number(value2)
        result_output = self.format_number(result)

        # 과제에서 지정한 형식으로 결과 문장을 만든다.
        result_text = (
            f'{value1_output} {symbol} '
            f'{value2_output} = {result_output}'
        )

        # 계산 결과를 현재 calculator 터미널에 출력한다.
        self.get_logger().info(result_text)

        # cal_result Topic으로 같은 결과 문장을 publish한다.
        result_message = String()
        result_message.data = result_text

        self.result_publisher.publish(result_message)


def main(args=None):
    rclpy.init(args=args)
    node = Calculator()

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

