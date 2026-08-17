import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/funanlu/home/lufunan/learn_ros/Chap3/topic_practice_ws/install/status_publisher'
