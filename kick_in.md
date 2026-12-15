
# 分布式通信
ROS1中所有节点都需要在节点管理器ROS Master的管理下进行工作，一旦Master出现问题，系统就面临宕机的风险
ROS2实现了真正的分布式，不再有Master这个角色，借助一种全新的通信框架DDS，为所有节点的通信提供可靠保障





ROS1原有的接口已经无法满足需求，ROS2结合C++最新标准和Python3语言特性，设计了更具通用性的API

ROS1中使用的rosbuild和catkin问题诸多，尤其是针对代码较多的大项目以及Python编写的项目，编译、链接经常会出错，
ROS2对这些问题也进行了优化，重新优化后的编译系统叫做ament和colcon


# 节点通信
ROS2把这个最不稳定的角色请走了，节点可以通过另外一套discovery——自发现机制，找到彼此，从而建立稳定的通信连接。

# Clinet Library
中间层是ROS封装好的标准通信接口，我们写程序的时候，会频繁和这些通信接口打交道，比如发布一个图像的数据，接收一个雷达的信息，
客户端库会再调用底层复杂的驱动和通信协议，让我们的开发变得更加简单明了。

# DDS 通信
在ROS1中，ROS通信依赖底层的TCP和UDP协议，而在ROS2中，通信协议更换成了更加复杂但也更加完善的DDS系统

在进程内需要进行大量数据的通信，ROS1和ROS2都提供了基于共享内存的通信方法



## 启动节点
ros2 run turtlesim turtlesim_node

ros2 node list [正在运行的节点]

ros2 node info /turtlesim [查看正在运行的某个节点的详细信息]

ros2 topic list

ros2 topic echo /turtle1/pose

ros2 topic pub --rate 1 /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.8}}"


## 工作空间
dev_ws
rosdepc install -i --from-path src --rosdistro humble -y   [用rosdepc工具ROS功能包的package.xml,把里面声明的系统依赖全部解析并安装好]


## 功能包 package

建立功能包
ros2 pkg create --build-type &lt;build-type&gt; &lt;package_name&gt;

