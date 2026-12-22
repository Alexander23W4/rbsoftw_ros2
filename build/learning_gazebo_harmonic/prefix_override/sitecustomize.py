import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/wang/ros2/dev_ws_start/install/learning_gazebo_harmonic'
