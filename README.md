# ROS 2 R2D2 Robot

A custom R2D2-inspired robot model developed using **ROS 2 Humble**, **URDF** and **Python**.

## Project Overview

This project explores robot description, joint control, and coordinate transformations using ROS 2.

### Current Features

- Custom robot model using URDF.
- Revolute joint for body tilting.
- Continuous joint for head rotation.
- Python-based joint-state publisher.
- Dynamic TF broadcasting between `odom` and `axis`.
- Robot movement through changing joint states and transforms.

## Technology Stack

- Ubuntu 22.04
- ROS 2 Humble
- Python 3
- URDF
- RViz
- TF2

## Package Structure

```text
urdf_tutorial_r2d2/
├── launch/
│   └── demo.launch.py
├── urdf/
│   └── r2d2.urdf.xml
├── urdf_tutorial_r2d2/
│   ├── __init__.py
│   └── state_publisher.py
├── resource/
├── test/
├── package.xml
├── setup.py
└── setup.cfg
```

## Installation

Source ROS 2 Humble:

```bash
source /opt/ros/humble/setup.bash
```

Build the workspace:

```bash
cd ~/my_robot/ros2_ws
colcon build --symlink-install
source install/setup.bash
```

## Launch

```bash
ros2 launch urdf_tutorial_r2d2 demo.launch.py
```

## Verify Joint States

```bash
ros2 topic echo /joint_states
```

The current Python publisher publishes the `tilt` and `swivel` joints.

## Current Development Status

The initial robot model and Python state publisher are implemented. Further work will focus on improving the robot's visual geometry, documentation, and visualization.

## License

See the [LICENSE](LICENSE) file.
# ros2
