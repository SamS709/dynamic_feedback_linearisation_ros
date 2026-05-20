# Unicycle Dynamic Feedback Linearization Node

This ROS2 node implements the dynamic feedback linearization controller described in the paper:

> **"Stabilization of the Unicycle via Dynamic Feedback Linearization"**  
> De Luca, Oriolo, Vendittelli, IFAC 2000

The node is designed for use with `turtlesim`, but can be easily adapted to any robot that publishes odometry and accepts velocity commands. To adapt, simply change the subscribed and published topics to match your robot's interface.

- **Input:** Robot pose (odometry)
- **Output:** Velocity commands (Twist)

See the documentation for the implementation in the unicycle_controller_explenation.pdf file.

The Powerpoint presentation is the presentation.pdf file.