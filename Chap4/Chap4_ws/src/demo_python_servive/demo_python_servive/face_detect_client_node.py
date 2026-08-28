import rclpy
from rclpy.node import Node
from chap4_interfaces.srv import FaceDetector
import face_recognition
import cv2
import os
from ament_index_python.packages import get_package_share_directory #获取功能报share目录绝对路径
from cv_bridge import CvBridge
import time

class FaceDetectClient(Node):
    def __init__(self):
        super().__init__('face_detect_client_node')
        self.bridge = CvBridge()
        self.default_image_path = os.path.join(get_package_share_directory('demo_python_servive'),'resource/test1.jpg')
        self.get_logger().info("人脸检测客户端已开启")
        self.client = self.create_client(FaceDetector,'face_detect')
        self.image = cv2.imread(self.default_image_path)
        cv2.imshow('0',self.image)

    def send_reqquest(self):
        #1判断服务端是否在线
        while self.client.wait_for_service(timeout_sec=1.0) is False:
            self.get_logger().info("等待服务器上线")
        #2构造request
        request = FaceDetector.Request()
        request.image = self.bridge.cv2_to_imgmsg(self.image)
        #3发送请求并等待处理完成
        future = self.client.call_async(request)  #现在的future并不包含相应结果，要等待服务端处理完成才会把结果方回到future中
        rclpy.spin_until_future_complete(self,future)    # 边接受结果，边查看future是否完成
        response = future.result()  #获取相应
        self.get_logger().info(f"接收到相应，共有{response.number}个人脸，耗时{response.use_time}s")
        self.show_response(response)

    def show_response(self,response):
        for i in range(response.number):
            top = response.top[i]
            right = response.right[i]
            bottom = response.bottom[i]
            left = response.left[i]
            cv2.rectangle(self.image,(left,top),(right,bottom),(255,0,0),4)
        cv2.imshow(f'Face_Detect_Result{i}',self.image)
        cv2.waitKey(0)


def main():
    rclpy.init()
    node = FaceDetectClient()
    node.send_reqquest()
    rclpy.spin(node)
    rclpy.shutdown()