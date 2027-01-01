# Robotics and ROS 2 glossary

## Node

A ROS participant with a focused job, such as publishing sensor data.

## Topic

A named stream connecting publishers to compatible subscribers.

## Message

One typed sample sent on a topic.

## Interface

A reusable definition of message fields or service/action contracts.

## Package

A unit of source and metadata that can be built and installed.

## Workspace

A directory in which related packages are developed and built.

## Overlay

A workspace sourced above an existing installation (the underlay).

## colcon

A build/test orchestration tool that orders packages by dependency.

## rosdep

A tool for resolving declared package dependencies to system dependency rules; it does not replace colcon.

## Publisher

An endpoint that offers messages on a topic.

## Subscriber

An endpoint that requests messages from a topic and delivers them to a callback.

## Service

A typed request/response operation between a client and server.

## Action

A protocol for goal-oriented work with feedback, result, status and cancellation handling.

## Goal

The requested work submitted to an action server.

## Feedback

Intermediate information while an action goal is executing.

## Result

The final action payload, interpreted together with its terminal status.

## Callback

A function invoked when an event such as a timer, message or request is ready.

## Executor

The mechanism that waits for work and schedules callbacks.

## Callback group

A set of callbacks with concurrency rules, such as mutually exclusive or reentrant.

## Lifecycle

A managed node state machine separating configuration, activation, deactivation and cleanup.

## QoS

Quality of Service policies for reliability, history, durability and related behavior.

## DDS

Data Distribution Service: a standard for data-centric distributed communication.

## RMW

The ROS middleware abstraction and a selected implementation bridging ROS APIs to a middleware.

## Domain ID

A discovery grouping identifier in the usual DDS setup; not a security boundary.

## Durability

Whether a publisher retains samples for compatible late joiners.

## History/depth

Which samples are retained and how many for KEEP_LAST.

## Fast DDS / Cyclone DDS

Distinct DDS implementations usable through their ROS RMW adapters.

## Zenoh

A different communication middleware with a ROS RMW implementation; not a DDS implementation.

## Part 2 modeling terminology

### Robot model

A representation of geometry, structure, motion, dynamics or interactions chosen for a particular engineering question.

### Link

A rigid robot part or reference frame. Its frame need not coincide with its visual center.

### Joint

A parent-child connection defining relative motion and its frame/axis/limits.

### Degrees of freedom (DOF)

The number of independent configuration variables; the RRBot has two revolute DOF.

### URDF

Unified Robot Description Format, an XML-based description of rigid links and joints in a rooted tree.

### Xacro

XML macro preprocessing for properties, expressions, reusable components and conditional descriptions; output is ordinary URDF.

### Visual / collision / inertial

Separate descriptions of appearance, collision shape and mass distribution. Only visual geometry exists in the migrated RRBot.

### Joint origin / visual origin

A joint origin places the joint frame relative to its parent at zero position; a visual origin places geometry relative to its link.

### Forward / inverse kinematics

Forward maps joint values to poses; inverse seeks configurations for a requested pose and may have multiple or no solutions.

### TF / TF2

ROS transform data and tooling for relating timestamped coordinate frames. Dynamic transforms use /tf; fixed transforms use /tf_static.

### Robot State Publisher

A node that reads URDF and joint positions to compute link transforms; in this setup also publishes retained robot_description.

### Joint State Publisher

A tool that publishes joint positions from a model; its GUI adds sliders, not physical motor control.

### RViz2

A ROS 3D data/model visualizer; it is not a physics simulator.

### CAD / mesh

CAD describes engineered parts/assemblies; a mesh represents surfaces. Mesh export alone does not define joints or complete physical properties.
