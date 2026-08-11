#include <chrono>
#include "rclcpp/rclcpp.hpp"
#include "geometry_msgs/msg/twist.hpp"
#include "turtlesim/msg/pose.hpp"

using namespace std::chrono_literals;

class TurtleControl:public rclcpp::Node
{
private:
    rclcpp::Publisher<geometry_msgs::msg::Twist>::SharedPtr publisher_;    
    rclcpp::Subscription<turtlesim::msg::Pose>::SharedPtr subscriber_; //订阅者智能指针
    double target_x_{7.0};
    double target_y_{7.0};
    double k_{1.0};
    double max_speed_{3.0}; //最大速度

public:
        explicit TurtleControl(const std::string& node_name) :Node(node_name)
        {
            publisher_ = this->create_publisher<geometry_msgs::msg::Twist>("/turtle1/cmd_vel",10);
            subscriber_ = this->create_subscription<turtlesim::msg::Pose>("/turtle1/pose",10,std::bind(&TurtleControl::on_pose_received_,this,std::placeholders::_1));
        }
        void on_pose_received_(const turtlesim::msg::Pose::SharedPtr pose) //参数：受到数据的共享指针
        {
            //1. 获取当前位置
            auto current_x = pose->x;
            auto current_y = pose->y;        
            RCLCPP_INFO(get_logger(),"当前x=%f,y=%f",current_x,current_y);

            //2. 计算当前海龟位置和目标位置之间的距离差和角度差
            auto distance = std::sqrt(
                (target_x_-current_x)*(target_x_-current_x)+
                (target_y_-current_y)*(target_y_-current_y)
            );
            auto angle = std::atan2((target_y_-current_y),(target_x_-current_x))-pose->theta;
            RCLCPP_INFO(get_logger(),"当前距离差为%.1f,角度差为%.1f",distance,angle);
        
            //3. 控制策略
            auto msg = geometry_msgs::msg::Twist();
            if(distance > 0.1){
                if(fabs(angle)>0.2){
                    msg.angular.z = fabs(angle);
                }
                
                else{
                    msg.linear.x = k_*distance;
                }
            }
            RCLCPP_INFO(get_logger(),"校准县速度为%.1f，角速度为%.1f",msg.linear.x,msg.angular.z);

            //4. 限制最大线速度
            if(msg.linear.x>max_speed_){
                msg.linear.x = max_speed_;
            }
            publisher_->publish(msg);
            RCLCPP_INFO(get_logger(),"已发布控制");

       }
};

int main(int argc,char** argv)
{
    rclcpp::init(argc,argv);
    auto node = std::make_shared<TurtleControl>("turtle_control");
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
}