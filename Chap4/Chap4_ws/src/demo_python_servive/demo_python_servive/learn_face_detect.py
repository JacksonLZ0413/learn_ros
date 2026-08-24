from email.policy import default

import face_recognition
import cv2
from ament_index_python.packages import get_package_share_directory #获取功能报share目录绝对路径
import os

def main():
    #获取绝对路径
    default_image_path = os.path.join(get_package_share_directory('demo_python_servive'),'resource/default.jpg')
    print(f"图片路径：{default_image_path}")
    #加载图片
    image = cv2.imread(default_image_path)
    cv2.imshow('Start',image)
    #确定人脸位置
    face_location = face_recognition.face_locations(image,number_of_times_to_upsample=1,model="hog")
    #绘制人脸框
    for top,right,bottom,left in face_location:
        cv2.rectangle(image,(left,top),(right,bottom),(255,0,0),2)

    #结果显示
    cv2.imshow('Face Detecte Result',image)
    cv2.waitKey(0)