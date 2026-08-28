import rclpy
from rclpy.node import Node
from chap4_interfaces.srv import FaceDetector
import face_recognition
import cv2
import os
from ament_index_python.packages import get_package_share_directory #获取功能报share目录绝对路径
from cv_bridge import CvBridge
import time

class FaceDetectNode(Node):
    def __init__(self):
        super().__init__('face_detect_node')
        self.service_ = self.create_service(FaceDetector,'face_detect',self.detect_callback)
        self.bridge = CvBridge()
        self.number_of_times_to_upsample = 1
        self.model = 'hog'
        self.default_path = os.path.join(get_package_share_directory('demo_python_servive'),'resource/default.jpg')
        self.get_logger().info(f"初始化完毕")


    def detect_callback(self, request, response):
        if request.image.data:
            cv_image = self.bridge.imgmsg_to_cv2(request.image)
        else:
            cv_image = cv2.imread(self.default_path)
            self.get_logger().info(f"传入为空，引用默认图片")
        #cv_image为cv格式
        start_time = time.time()
        self.get_logger().info(f"开始识别")

        #图像处理
        face_location = face_recognition.face_locations(cv_image,number_of_times_to_upsample=self.number_of_times_to_upsample,model=self.model)
        response.use_time = time.time()-start_time
        response.number = len(face_location)
        for top,right,bottom,left in face_location:
            response.top.append(top)
            response.right.append(right)
            response.bottom.append(bottom)
            response.left.append(left)
        
        return response  # 必须返回response


def main():
    rclpy.init()
    node = FaceDetectNode()
    rclpy.spin(node)
    rclpy.shutdown()
