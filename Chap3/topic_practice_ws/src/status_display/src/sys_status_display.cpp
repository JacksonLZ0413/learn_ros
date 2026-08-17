#include <QApplication>
#include <QLabel>
#include <QString>
#include <QMetaObject>
#include <rclcpp/rclcpp.hpp>
#include <status_interfaces/msg/system_status.hpp>

using SystemStatus = status_interfaces::msg::SystemStatus;

class SysStatusDisplay : public rclcpp::Node
{
private:
    rclcpp::Subscription<SystemStatus>::SharedPtr subscriber_;
    QLabel* label_;
public:
    SysStatusDisplay() : Node("sys_status_display")
    {
        RCLCPP_INFO(this->get_logger(),"1. 类初始化完毕");
        label_ = new QLabel();
        subscriber_ = this->create_subscription<SystemStatus>(
            "sys_status", 10,
            [this](const SystemStatus::SharedPtr msg) -> void {
                RCLCPP_INFO(this->get_logger(), "2. 收到系统状态数据, 主机名: %s",msg->host_name.c_str());
                label_->setText(get_qstr_from_msg(msg));
            });
        label_->setText(get_qstr_from_msg(std::make_shared<SystemStatus>()));
        RCLCPP_INFO(this->get_logger(),"3. 脱离回调函数");
        label_->show();
    }

    QString get_qstr_from_msg(const SystemStatus::SharedPtr msg)
    {
        std::stringstream show_str;
        show_str << "==========系统状态可视化工具==========\n"
        << "数 据 时 间：\t"<< msg->stamp.sec << "\ts\n"
        << "主 机 名 称：\t"<< msg->host_name << "\t\n"
        << "CPU 使用率：\t"<< msg->cpu_percent << "\t\n"
        << "内存总大小：\t"<< msg->memory_total << "\tMB\n"
        << "内存使用率：\t"<< msg->memory_percent << "\tMB\n"
        << "网络上传量：\t"<< msg->net_sent << "\tMB\n"
        << "网络接受量：\t"<< msg->net_recv << "\tMB\n"
        << "===================================";
        return QString::fromStdString(show_str.str());
    }
};

int main(int argc, char **argv)
{
    rclcpp::init(argc,argv);
    QApplication app(argc, argv);
    auto node = std::make_shared<SysStatusDisplay>();
    std::thread spin_thread([&]()->void
    {
        rclcpp::spin(node);
    });
    spin_thread.detach();
    app.exec();
    return 0;
}
