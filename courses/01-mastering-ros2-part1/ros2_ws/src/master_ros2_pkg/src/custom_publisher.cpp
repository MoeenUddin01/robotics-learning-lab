
#include <chrono>
#include <functional>
#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "master_ros2_interface/msg/custom_msg.hpp"

using namespace std::chrono_literals;

class CustomPublisher : public rclcpp::Node
{
public:
    CustomPublisher() : Node("custom_publisher")
    {
        auto qos = rclcpp::QoS(rclcpp::KeepLast(10));
        qos.reliable();
        qos.durability_volatile();
        publisher_ =
            this->create_publisher<
                master_ros2_interface::msg::CustomMsg>(
                    "custom_topic", qos);

        timer_ = this->create_wall_timer(
            1s,
            std::bind(&CustomPublisher::publish_message, this));
    }

private:
    void publish_message()
    {
        master_ros2_interface::msg::CustomMsg msg;

        msg.data = "Hello Robot";
        msg.number = 42;

        publisher_->publish(msg);

        RCLCPP_INFO(
            this->get_logger(),
            "Publishing: %s, %d",
            msg.data.c_str(),
            msg.number);
    }

    rclcpp::Publisher<
        master_ros2_interface::msg::CustomMsg>::SharedPtr publisher_;

    rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char *argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<CustomPublisher>());
    rclcpp::shutdown();
    return 0;
}
