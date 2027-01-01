#!/usr/bin/env python3
"""New follow-on headless check of the migrated standalone RRBot, not a GUI test."""
import math
import os
from pathlib import Path
import signal
import subprocess
import tempfile
import time
import xml.etree.ElementTree as ET

os.environ.setdefault('ROS_DOMAIN_ID', '96')

import rclpy
from rclpy.qos import DurabilityPolicy, QoSProfile, ReliabilityPolicy
from sensor_msgs.msg import JointState
from std_msgs.msg import String
from tf2_ros import Buffer, TransformListener

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / 'courses/02-robot-modeling-simulation-control/modules/01-robot-3d-modeling/practicals/01-simple-rrbot/simple_rrbot.urdf'


def start(package, executable, output, *arguments):
    return subprocess.Popen(['ros2', 'run', package, executable, *arguments],
                            stdout=output, stderr=subprocess.STDOUT, start_new_session=True)


def stop(process):
    if process.poll() is None:
        os.killpg(process.pid, signal.SIGINT)
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()


def wait_for(node, predicate, processes):
    deadline = time.monotonic() + 15
    while time.monotonic() < deadline:
        if any(p.poll() is not None for p in processes):
            raise RuntimeError('A ROS node exited before the expected observation')
        rclpy.spin_once(node, timeout_sec=0.1)
        if predicate():
            return
    raise TimeoutError('Expected description, joint states or transforms did not arrive within 15s')


def main():
    model = ET.parse(MODEL).getroot()
    assert model.get('name') == 'rrbot'
    assert len(model.findall('link')) == 4 and len(model.findall('joint')) == 3
    assert {j.get('name') for j in model.findall('joint') if j.get('type') == 'revolute'} == {'joint1', 'joint2'}
    print('PASS model identity: rrbot, four links, three joints, two revolute DOF', flush=True)
    rclpy.init()
    node = rclpy.create_node('rrbot_verification_probe')
    descriptions = []
    joint_states = []
    qos = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL,
                     reliability=ReliabilityPolicy.RELIABLE)
    buffer = Buffer()
    listener = TransformListener(buffer, node)
    subscriptions = []
    try:
        for q1, q2 in [(0.0, 0.0), (0.5, -0.25)]:
            with tempfile.TemporaryFile(mode='w+') as rsp_log, tempfile.TemporaryFile(mode='w+') as jsp_log:
                rsp = start('robot_state_publisher', 'robot_state_publisher', rsp_log, str(MODEL))
                jsp = None
                try:
                    # Subscribe after startup to exercise retained description delivery.
                    time.sleep(1)
                    descriptions.clear()
                    joint_states.clear()
                    subscriptions.append(node.create_subscription(String, '/robot_description', descriptions.append, qos))
                    subscriptions.append(node.create_subscription(JointState, '/joint_states', joint_states.append, 10))
                    wait_for(node, lambda: bool(descriptions), [rsp])
                    assert descriptions[-1].data == MODEL.read_text()
                    print('PASS late description subscriber: retained URDF matches repository file', flush=True)
                    jsp = start('joint_state_publisher', 'joint_state_publisher', jsp_log,
                                '--ros-args', '-p', f'zeros.joint1:={q1}', '-p', f'zeros.joint2:={q2}')

                    def matches():
                        if not joint_states:
                            return False
                        positions = dict(zip(joint_states[-1].name, joint_states[-1].position))
                        return (math.isclose(positions.get('joint1', math.inf), q1, abs_tol=1e-6)
                                and math.isclose(positions.get('joint2', math.inf), q2, abs_tol=1e-6))

                    wait_for(node, matches, [rsp, jsp])
                    wait_for(node, lambda: buffer.can_transform('world', 'single_rrbot_link3', rclpy.time.Time()), [rsp, jsp])
                    transform = buffer.lookup_transform('world', 'single_rrbot_link3', rclpy.time.Time()).transform
                    expected = (math.sin(q1), 0.0, 0.2 + math.cos(q1))
                    actual = (transform.translation.x, transform.translation.y, transform.translation.z)
                    assert all(math.isclose(a, b, abs_tol=1e-6) for a, b in zip(actual, expected)), (actual, expected)
                    rotation = transform.rotation
                    assert math.isclose(rotation.y, math.sin((q1 + q2) / 2), abs_tol=1e-6)
                    assert math.isclose(rotation.w, math.cos((q1 + q2) / 2), abs_tol=1e-6)
                    assert math.isclose(rotation.x, 0.0, abs_tol=1e-6) and math.isclose(rotation.z, 0.0, abs_tol=1e-6)
                    base = buffer.lookup_transform('world', 'single_rrbot_link1', rclpy.time.Time()).transform
                    assert math.isclose(base.translation.z, 0.1, abs_tol=1e-6)
                    print(f'PASS /joint_states and composed TF at q=({q1}, {q2}): link3 xyz={tuple(round(v, 6) for v in actual)}', flush=True)
                finally:
                    if jsp is not None:
                        stop(jsp)
                    stop(rsp)
                    for subscription in subscriptions:
                        node.destroy_subscription(subscription)
                    subscriptions.clear()
                    buffer.clear()
        print('PASS headless description/joint-state/TF checks; RViz rendering and slider interaction NOT tested', flush=True)
    finally:
        listener.unregister()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
