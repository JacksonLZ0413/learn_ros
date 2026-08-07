#model
"""
import rclpy
from rclpy import Node
class NovelPubNode(Node):
    def __init__(self, node_name):
        super().__init__(node_name)
        self.get_logger().info(f'{node_name},启动！')

def main():
    rclpy.init()
    node = NovelPubNode('novel_pub')
    rclpy.spin(node)
    rclpy.shutdown(node)

"""


import rclpy
from rclpy.node import Node
import requests
from example_interfaces.msg import String
from queue import Queue

class NovelPubNode(Node):
    def __init__(self, node_name):
        super().__init__(node_name)
        self.get_logger().info(f'{node_name},启动！')
        self.novels_queue_ = Queue()
        self.novel_publisher_ = self.create_publisher(String, 'novel_topic', 10)
        #self.create_publisher(消息接口，话题名称，服务质量：数字大小为队列大小)
        self.create_timer(5.0, self.timer_callback)
        #self.create_timer(定时器周期，回调函数)
        

    def timer_callback(self):
        if self.novels_queue_.qsize() >0:
            line = self.novels_queue_.get()
            msg = String()
            msg.data = line
            self.novel_publisher_.publish(msg)
            self.get_logger().info(f'{msg}发布了')
        #self.novel_publisher_.publish()
        pass

    def download(self, url):
        response = requests.get(url)
        response.encoding = 'utf-8'
        text = response.text
        text.splitlines()
        self.get_logger().info(f'{url},{len(text)},开始下载!')
        for line in text.splitlines():
            self.novels_queue_.put(line)

def main():
    rclpy.init()
    node = NovelPubNode('novel_pub')
    node.download('http://0.0.0.0:8000/noval1.txt')
    rclpy.spin(node)
    rclpy.shutdown(node)
