# Cpp

The original nodes use inheritance from rclcpp::Node, std::shared_ptr ownership, std::bind callbacks and std::chrono_literals for a 1s timer. Retain publishers, subscriptions and timers as members. Study object lifetime before adding concurrency. See [the C++ practical](../../courses/01-mastering-ros2-part1/lessons/03-cpp-pub-sub/README.md).
