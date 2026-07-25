#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Listener3(Node):
    """
    /topic2에서 'Now data is N' 문자열을 받아 N을 slicing으로 추출하고,
    소수, 피보나치, 홀짝 순서로 판단하는 노드이다.
    """

    def __init__(self):
        super().__init__('listener3')

        self.subscription = self.create_subscription(
            String,
            '/topic2',
            self.listener_callback,
            10
        )

    def is_prime(self, n):
        """
        n이 소수이면 True, 소수가 아니면 False를 반환한다.

        소수는 1보다 크면서 1과 자기 자신만 약수로 가지는 수이다.
        따라서 0과 1은 소수가 아니다.
        """
        if n < 2:
            return False

        # 2는 유일한 짝수 소수이다.
        if n == 2:
            return True

        # 2보다 큰 짝수는 소수가 아니다.
        if n % 2 == 0:
            return False

        # 3부터 n의 제곱근 범위까지만 홀수로 나누어 본다.
        divisor = 3

        while divisor * divisor <= n:
            if n % divisor == 0:
                return False

            divisor += 2

        return True

    def is_fibonacci(self, n):
        """
        n이 피보나치 수열에 속하면 True를 반환한다.

        피보나치 수열:
        0, 1, 1, 2, 3, 5, 8, 13, 21, ...
        """
        a = 0
        b = 1

        while a < n:
            a, b = b, a + b

        return a == n

    def listener_callback(self, msg):
        text = msg.data

        # 과제에서 정한 고정 앞부분이다.
        prefix = 'Now data is '

        # 잘못된 형식이 들어오는 경우를 확인한다.
        if not text.startswith(prefix):
            self.get_logger().info(
                f"Subscribed: '{text}' Invalid message format"
            )
            return

        try:
            # slicing을 사용한다.
            # text에서 'Now data is ' 이후 부분만 잘라 낸다.
            number_text = text[len(prefix):]

            # 잘라 낸 문자열을 정수로 변환하여 n에 저장한다.
            n = int(number_text)
        except ValueError:
            self.get_logger().info(
                f"Subscribed: '{text}' Invalid number"
            )
            return

        # 과제에서 정한 판단 우선순위를 그대로 적용한다.
        # if - elif - else 구조를 사용하므로 결과는 하나만 선택된다.
        if self.is_prime(n):
            result_text = 'N is Prime'

        elif self.is_fibonacci(n):
            result_text = 'N is in Fibonacci'

        elif n % 2 == 1:
            result_text = 'N is Odd'

        else:
            result_text = 'N is Even'

        # 과제에서 요구한 출력 형식에 맞추어 한 줄로 출력한다.
        self.get_logger().info(
            f"Subscribed: '{text}' {result_text}"
        )


def main(args=None):
    rclpy.init(args=args)
    node = Listener3()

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
