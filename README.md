이번 과제에서 사용한 Topic은 다음과 같다.

/matrix_1d
/matrix_2d
/topic2
/cal_request
/cal_result
/user_question
Message

**Publisher와 Subscriber가 주고받는 데이터 형식이다.

이번 과제에서는 다음 Message를 사용하였다.

Int32
Int32MultiArray
String
Int32MultiArray

여러 개의 정수를 하나의 배열 형태로 전송할 수 있는 Message이다.

1차원 배열과 2차원 배열을 전송하는 문제에서 사용하였다.

**Random

Python의 random 라이브러리를 사용하여 랜덤 숫자와 배열을 생성하였다.

랜덤 정수 생성
랜덤 배열 생성
업다운 게임 정답 생성

**Timer

create_timer()를 사용하여 일정 시간마다 Publisher가 데이터를 전송하도록 구현하였다.

Console Script

setup.py의 entry_points에 실행 파일을 등록하여

ros2 run sub_pub_pkg 실행파일명

형태로 실행할 수 있도록 설정하였다.

**과제를 수행하며 새롭게 알게 된 점
Int32MultiArray를 이용하면 여러 개의 데이터를 배열 형태로 전송할 수 있다는 것을 알게 되었다.

Publisher에서 보낸 데이터를 Subscriber에서 원하는 형태로 가공하여 사용할 수 있다는 것을 확인하였다.

GitHub 업로드 과정에서 인증(Authentication) 오류가 발생하였다.

GitHub 비밀번호 대신 Personal Access Token(PAT)을 사용해야 한다는 점을 확인하고 인증 방식을 수정하였다.

colcon build 후에는 반드시 source install/setup.bash를 실행해야 수정한 코드가 반영된다는 것을 배웠다.

ROS2에서는 Topic 이름과 Message 타입이 Publisher와 Subscriber에서 반드시 동일해야 정상적으로 통신된다는 것을 알게 되었다.

GitHub를 이용하여 ROS2 Workspace를 버전 관리하고 업로드하는 과정을 경험하였다.
