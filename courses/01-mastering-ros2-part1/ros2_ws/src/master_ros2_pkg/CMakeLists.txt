
cmake_minimum_required(VERSION 3.8)
project(master_ros2_pkg)

if(NOT CMAKE_CXX_STANDARD)
  set(CMAKE_CXX_STANDARD 17)
endif()

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(std_msgs REQUIRED)
find_package(master_ros2_interface REQUIRED)

add_executable(publisher_node src/publisher_node.cpp)
ament_target_dependencies(publisher_node rclcpp std_msgs)

add_executable(subscriber_node src/subscriber_node.cpp)
ament_target_dependencies(subscriber_node rclcpp std_msgs)

add_executable(custom_publisher src/custom_publisher.cpp)
ament_target_dependencies(custom_publisher rclcpp master_ros2_interface)

add_executable(custom_subscriber src/custom_subscriber.cpp)
ament_target_dependencies(custom_subscriber rclcpp master_ros2_interface)

install(TARGETS
  publisher_node
  subscriber_node
  custom_publisher
  custom_subscriber
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
