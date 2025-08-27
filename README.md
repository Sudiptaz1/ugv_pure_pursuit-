# ugv_pure_pursuit
Pure Pursuit path following for a differential-drive UGV (turtlesim). Loads waypoints, computes curvature, publishes cmd_vel. Parameters + launch + test + CI.

## Quick start
```
mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
git clone https://github.com/<your-user>/ugv_pure_pursuit.git
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash
ros2 launch ugv_pure_pursuit demo.launch.py
```
