#include "rclcpp/rclcpp.hpp"
#include "chap4_interfaces/srv/patrol.hpp"
#include <chrono>
using Patrol = chap4_interfaces::srv::Patrol;
using namespace std::chrono_literals;

class PatrolClient : public rclcpp::Node
{
public:
    PatrolClient():Node("turtle_controler")
    {
        patrol_client_ = this->create_client<Patrol>("partrol");
        srand(time(NULL)); //初始化随机数种子（时间相关）
        timer_ = this->create_wall_timer(10s,[&]()->void{
            //判断服务在线
            while(!patrol_client_ -> wait_for_service(1s))
            {
                if(!rclcpp::ok())
                {
                    RCLCPP_ERROR(get_logger(),"等待服务上线过程中被中断");
                    return;
                }
                RCLCPP_INFO(get_logger(),"等待服务上线...");
            }
            //创建请求对象
            auto request = std::make_shared<Patrol::Request>();
            request -> target_x = rand() % 13;
            request -> target_y = rand() % 13;
            RCLCPP_INFO(get_logger(),"准备好目标点为x=%.1f,y=%.1f",request->target_x,request->target_y);
            //发送请求
            auto result = this -> patrol_client_ -> async_send_request(request,[&](rclcpp::Client<Patrol>::SharedFuture future){
                auto response = future.get();
                if(response -> result == Patrol::Response::SUCCESS)
                {
                    RCLCPP_INFO(get_logger(),"请求巡逻点成功");
                }
                if(response -> result == Patrol::Response::FAIL)
                {
                    RCLCPP_ERROR(get_logger(),"请求巡逻点失败");
                }
            });

        });
    }
private:
    rclcpp::Client<Patrol>::SharedPtr patrol_client_;
    rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc,char** argv)
{
    rclcpp::init(argc,argv);
    auto node = std::make_shared<PatrolClient>();
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
}