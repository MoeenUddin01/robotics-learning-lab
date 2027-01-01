
#include <functional>
#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "master_ros2_interface/msg/custom_msg.hpp"

class CustomSubscriber : public rclcpp::Node
{
public:
    CustomSubscriber() : Node("custom_subscriber")
    {
        subscription_ =
            this->create_subscription<
                master_ros2_interface::msg::CustomMsg>(
                    "custom_topic",
                    10,
                    std::bind(
                        &CustomSubscriber::message_callback,
                        this,
                        std::placeholders::_1));
    }

private:
    void message_callback(
        const master_ros2_interface::msg::CustomMsg::SharedPtr msg)
    {
        RCLCPP_INFO(
            this->get_logger(),
            "Received: %s, %d",
            msg->data.c_str(),
            msg->number);
    }

    rclcpp::Subscription<
        master_ros2_interface::msg::CustomMsg>::SharedPtr subscription_;
};

int main(int argc, char *argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<CustomSubscriber>());
    rclcpp::shutdown();
    return 0;
}
