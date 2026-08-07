import rclpy
from rclpy.node import Node
import requests
from example_interfaces.msg import String
from queue import Queue
import time
import threading
import espeakng

class NovelSubNode(Node):
    def __init__(self, node_name):
        super().__init__(node_name)
        self.get_logger().info(f'{node_name},启动！')
        self.novels_queue_ = Queue()
        self.novel_subscriber_ = self.create_subscription(String, 'novel_topic', self.novel_callback, 10)
        #self.create_subscription(消息接口，话题名称，回调函数，服务质量)
        self.speech_thread_ = threading.Thread(target=self.speak_thread)
        #创建线程:threading.Thread(target=线程函数)
        self.speech_thread_.start()

    def novel_callback(self, msg):
        self.get_logger().info(f'接收到信息：{msg.data}')

    def speak_thread(self):
        speaker = espeakng.Speaker()
        speaker.voice = 'zh'
        while rclpy.ok():
            if self.novels_queue_.qsize() > 0:
                line = self.novels_queue_.get()
                self.get_logger().info(f'阅读了：{line}')
                speaker.say(line)
                speaker.wait()
            else :
                #让当前线程休眠
                time.sleep(1)
    

    def download(self, url):
        response = requests.get(url)
        response.encoding = 'utf-8'
        text = response.text
        text.splitlines()
        for line in text.splitlines():
            self.get_logger().info(f'{line}')
            self.novels_queue_.put(line)

def main():
    rclpy.init()
    node = NovelSubNode('novel_sub')
    #node.download('http://0.0.0.0:8000/noval1.txt')
    #node.speak_thread()
    rclpy.spin(node)
    rclpy.shutdown(node)


