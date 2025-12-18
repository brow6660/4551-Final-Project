#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, Quaternion
from nav_msgs.msg import Odometry
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
import math
import time

class DiffDrive(Node):
    def __init__(self):
        super().__init__('fake_diff_drive')
        self.sub = self.create_subscription(Twist, 'cmd_vel', self.cmd_vel_cb, 10)
        self.odom_pub = self.create_publisher(Odometry, 'odom', 10)
        self.br = TransformBroadcaster(self)

        # Robot pose
        self.x = 1.0  # match spawn x
        self.y = 0.0  # match spawn y
        self.theta = 0.0

        # Velocities
        self.v = 0.0
        self.w = 0.0

        self.last_time = self.get_clock().now()

        self.timer = self.create_timer(0.05, self.update_pose)

    def cmd_vel_cb(self, msg):
        self.v = msg.linear.x
        self.w = msg.angular.z

    def update_pose(self):
        now = self.get_clock().now()
        dt = (now - self.last_time).nanoseconds * 1e-9
        self.last_time = now

        # Integrate pose
        self.x += self.v * math.cos(self.theta) * dt
        self.y += self.v * math.sin(self.theta) * dt
        self.theta += self.w * dt

        # Publish odom
        odom = Odometry()
        odom.header.stamp = now.to_msg()
        odom.header.frame_id = 'odom'
        odom.child_frame_id = 'base_link'
        odom.pose.pose.position.x = self.x
        odom.pose.pose.position.y = self.y
        odom.pose.pose.orientation.z = math.sin(self.theta/2.0)
        odom.pose.pose.orientation.w = math.cos(self.theta/2.0)
        self.odom_pub.publish(odom)

        # Publish TF
        t = TransformStamped()
        t.header.stamp = now.to_msg()
        t.header.frame_id = 'odom'
        t.child_frame_id = 'base_link'
        t.transform.translation.x = self.x
        t.transform.translation.y = self.y
        t.transform.translation.z = 0.0
        t.transform.rotation.z = math.sin(self.theta/2.0)
        t.transform.rotation.w = math.cos(self.theta/2.0)
        self.br.sendTransform(t)

def main(args=None):
    rclpy.init(args=args)
    node = DiffDrive()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
