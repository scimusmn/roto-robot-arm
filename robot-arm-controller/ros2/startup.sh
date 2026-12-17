#!/usr/bin/env bash
source /opt/ros/jazzy/setup.bash
source install/setup.bash

# The UF850 driver needs control, rich report and normal report sockets at launch.
robot_ip=192.168.1.210
deadline=$((SECONDS + 120))
echo "Waiting for UF850 at $robot_ip"
for port in 502 30002 30001; do
    until timeout 2 bash -c 'exec 3<>"/dev/tcp/$1/$2"' _ "$robot_ip" "$port" 2>/dev/null; do
        if (( SECONDS >= deadline )); then
            echo "UF850 startup timed out waiting for $robot_ip:$port" >&2
            exit 1
        fi
        sleep 1
    done
done
echo "UF850 TCP ports available, launching driver"
ros2 launch xarm_api uf850_driver.launch.py robot_ip:="$robot_ip" &
ros2 run js_control polar_serial
