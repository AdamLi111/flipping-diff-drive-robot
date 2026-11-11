# Flipping Differential-Drive Robot

**Author:** Haocheng Li

A differential-drive robot simulated in Gazebo and controlled through ROS 2. Instead of turning
around, it drives back and forth along a line by braking hard enough to flip over its own `y` axis,
through a world of Jersey Barriers and cardboard boxes.

## Video

https://github.com/user-attachments/assets/10492b3e-c6f3-4b69-b68b-31ab715c40d9

## Usage

### Simulation

```bash
ros2 launch diff_drive ddrive.launch.xml
```

This launches:

- The Gazebo server with `worlds/ddrive.world.sdf`, plus the Gazebo GUI. Closing the GUI shuts
  down everything.
- `ros_gz_bridge`, loaded into the same component container as the Gazebo server.
- `robot_state_publisher` and RViz, using `ddrive_rviz.launch.xml`.
- The robot, spawned from `/robot_description`.
- The `flip` node, which starts driving as soon as the robot's odometry appears.

### Viewing the robot in RViz only

```bash
ros2 launch diff_drive ddrive_rviz.launch.xml
```
