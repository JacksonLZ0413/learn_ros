import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/funanlu/公共的/learn_ros/Chap3/topic_ws/install/demo_python_topic'
