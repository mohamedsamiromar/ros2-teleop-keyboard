# Teleop Robot Controller

A ROS2 keyboard teleoperation node that lets you control any differential-drive robot in real time using WASD keys from the terminal.

---

## Overview

This package implements a lightweight ROS2 node that captures keyboard input and publishes standard `geometry_msgs/Twist` velocity commands to the `cmd_vel` topic. It works with any robot or simulator that subscribes to `cmd_vel` — including TurtleBot3, custom differential-drive robots, and Gazebo simulations.

---

## Features

- Real-time keyboard input with no Enter key required
- Standard `cmd_vel` / `Twist` message interface
- Automatic stop on unrecognized key press
- Clean shutdown on `Ctrl-C`
- Configurable linear and angular speeds

---

## Key Bindings

| Key | Action         |
|-----|----------------|
| `W` | Move Forward   |
| `S` | Move Backward  |
| `A` | Rotate Left    |
| `D` | Rotate Right   |
| Any other key | Stop |
| `Ctrl-C` | Quit |

---

## Default Speeds

| Parameter      | Value       |
|----------------|-------------|
| Linear speed   | `0.5 m/s`  |
| Angular speed  | `1.0 rad/s` |

---

## Requirements

- ROS2 (Humble / Iron / Jazzy)
- Python 3
- `rclpy`
- `geometry_msgs`

---

## Installation

```bash
# Clone into your ROS2 workspace
cd ~/ros2_ws/src
git clone https://github.com/<your-username>/teleop_robot.git

# Build the package
cd ~/ros2_ws
colcon build --packages-select teleop_controller

# Source the workspace
source install/setup.bash
```

---

## Usage

```bash
ros2 run teleop_controller teleop_node
```

You should see:

```
[INFO] [teleop_node]: Teleop node started. Use WASD keys to move the robot.
```

Then use `W`, `A`, `S`, `D` to control the robot. Each keypress logs the published velocity:

```
[INFO] [teleop_node]: Publishing: linear=0.5, angular=0.0
[INFO] [teleop_node]: Publishing: linear=0.0, angular=1.0
```

---

## How It Works

1. The node switches the terminal to **raw mode** using `termios` and `tty`, so keypresses are captured instantly without waiting for Enter.
2. Each key is mapped to a `(linear, angular)` pair via `move_bindings`.
3. A `Twist` message is constructed and published to `cmd_vel`.
4. On unrecognized input, a zero-velocity `Twist` is published to stop the robot safely.
5. Terminal settings are restored on exit.

---

## Project Structure

```
teleop_robot/
└── teleop_controller/
    ├── teleop_controller/
    │   └── teleop_node.py      # Main ROS2 node
    ├── package.xml             # ROS2 package manifest
    ├── setup.py                # Python package setup
    └── setup.cfg               # Build configuration
```

---

## License

MIT License — feel free to use and modify.
