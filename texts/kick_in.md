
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

pkg：表示功能包相关的功能；create：表示创建功能包；
build-type：表示新创建的功能包是C++还是Python的，如果使用C++或者C，那这里就跟ament_cmake，如果使用Python，就跟ament_python
package_name：新建功能包的名字。


## 节点 node

节点在机器人系统中的职责就是执行某些具体的任务，从计算机操作系统的角度来看，也叫做进程


编程接口初始化
创建节点并初始化
实现节点功能
销毁节点并关闭接口

## 话题 topic

发布/订阅模型: DDS的发布/订阅模型    publisher   subscriber  多对多

异步通信: 非实时性     (实时性强的通信不用topic)

话题通信数据的描述格式称之为消息 (消息有标准接口定义)   .msg


编程接口初始化
创建节点并初始化
创建发布者对象
创建并填充话题消息
发布话题消息
销毁节点并关闭接口

## 服务 service

同步通信  实时性(握手, 有请求+应答)   一对多

.srv

## 通信接口 .srv .msg

## 动作 action

用来描述机器人的一个运动过程
.action

这样一个需要执行一段时间的行为，使用动作的通信机制就更为合适，就像装了一个进度条，我们可以随时把控进度  还可以随时发送一个取消运动的命令

动作和服务类似，使用的也是客户端和服务器模型: 多对单
客户端发送动作的目标，想让机器人干什么  (多个)
服务器端执行动作过程， 控制机器人达到运动的目标，同时周期反馈动作执行过程中的状态。 (一个)

当客户端发送运动目标时，使用的是服务的请求调用，服务器端也会反馈一个应答，表示收到命令。
动作的反馈过程，其实就是一个话题的周期发布，服务器端是发布者，客户端是订阅者。

## 参数

数据传输方式
全局字典
参数可共享

ros2 param set param_declare robot_name turtle
