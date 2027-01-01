#!/usr/bin/env python3
"""Follow-on verification harness; source the repository overlay before running."""
import os
from pathlib import Path
import signal
import subprocess
import tempfile
import time

import rclpy
from rclpy.qos import DurabilityPolicy, QoSProfile, ReliabilityPolicy
from master_ros2_interface.msg import CustomMsg

# Dedicated domain: does not attach to the normal coursework graph.
os.environ.setdefault('ROS_DOMAIN_ID', '87')
prefix = subprocess.check_output(['ros2', 'pkg', 'prefix', 'master_ros2_pkg'], text=True).strip()
expected = Path(__file__).resolve().parents[1] / 'courses/01-mastering-ros2-part1/ros2_ws/install/master_ros2_pkg'
if Path(prefix).resolve() != expected.resolve():
    raise RuntimeError('Source the repository overlay; refusing to test the original workspace.')


def start(executable, stream):
    return subprocess.Popen([str(Path(prefix) / 'lib/master_ros2_pkg' / executable)],
                            stdout=stream, stderr=subprocess.STDOUT, start_new_session=True)


def stop(process):
    if process.poll() is None:
        os.killpg(process.pid, signal.SIGINT)
        try:
            process.wait(timeout=4)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()
    if process.returncode not in (0, -signal.SIGINT):
        raise RuntimeError(f'Node exited with {process.returncode}')


def pair(publisher, subscriber, message):
    with tempfile.TemporaryFile(mode='w+') as output, tempfile.TemporaryFile(mode='w+') as pub_output:
        sub = start(subscriber, output)
        pub = start(publisher, pub_output)
        try:
            deadline = time.monotonic() + 12
            while time.monotonic() < deadline:
                if pub.poll() is not None or sub.poll() is not None:
                    raise RuntimeError('Node exited before receipt')
                output.seek(0)
                if message in output.read():
                    print(f'PASS {publisher} -> {subscriber}: {message}', flush=True)
                    return
                time.sleep(0.2)
            raise AssertionError(f'No expected message from {subscriber}')
        finally:
            stop(pub)
            stop(sub)


def qos():
    rclpy.init()
    node = rclpy.create_node('lab_qos_probe')
    reliable = QoSProfile(depth=10, reliability=ReliabilityPolicy.RELIABLE,
                          durability=DurabilityPolicy.VOLATILE)
    best_effort = QoSProfile(depth=10, reliability=ReliabilityPolicy.BEST_EFFORT,
                             durability=DurabilityPolicy.VOLATILE)
    received = []
    subscription = node.create_subscription(CustomMsg, 'custom_topic', received.append, best_effort)
    try:
        with tempfile.TemporaryFile(mode='w+') as output:
            pub = start('custom_publisher', output)
            try:
                deadline = time.monotonic() + 12
                while not received and time.monotonic() < deadline:
                    rclpy.spin_once(node, timeout_sec=0.2)
                assert received and received[0].data == 'Hello Robot' and received[0].number == 42
                print('PASS QoS RELIABLE offer -> BEST_EFFORT request: received Hello Robot, 42', flush=True)
            finally:
                stop(pub)
        node.destroy_subscription(subscription)
        with tempfile.TemporaryFile(mode='w+') as output:
            sub = start('custom_subscriber', output)
            publisher = node.create_publisher(CustomMsg, 'custom_topic', best_effort)
            try:
                deadline = time.monotonic() + 6
                while time.monotonic() < deadline:
                    publisher.publish(CustomMsg(data='QoS probe', number=7))
                    rclpy.spin_once(node, timeout_sec=0.1)
                output.seek(0)
                text = output.read()
                assert 'incompatible QoS' in text and 'RELIABILITY' in text and 'Received:' not in text, text
                print('PASS QoS BEST_EFFORT offer -> RELIABLE request: incompatibility warning, no receipt', flush=True)
                node.destroy_publisher(publisher)
                publisher = node.create_publisher(CustomMsg, 'custom_topic', reliable)
                deadline = time.monotonic() + 12
                while time.monotonic() < deadline:
                    publisher.publish(CustomMsg(data='QoS probe', number=7))
                    rclpy.spin_once(node, timeout_sec=0.1)
                    output.seek(0)
                    if 'Received: QoS probe, 7' in output.read():
                        print('PASS QoS RELIABLE positive control: received QoS probe, 7', flush=True)
                        break
                else:
                    raise AssertionError('Reliable positive control failed')
            finally:
                node.destroy_publisher(publisher)
                stop(sub)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    pair('publisher_node', 'subscriber_node', 'Received: Hello from my C++ ROS 2 publisher!')
    pair('custom_publisher', 'custom_subscriber', 'Received: Hello Robot, 42')
    qos()
