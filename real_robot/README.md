# Installation

- Install and compile [Polymetis](https://github.com/intuitive-robots/irl_polymetis) (on workstation part)
    - Add `mkl==2024.0.0` in `polymetis/environment.yml`
- ``` pip install -r requirements.txt ```

# Usage

<!-- ## Robot PC

- Open Desk for P3 and P4 (can be found in the bookmarks)
- For both of the robots:
    - Unlock the joints
    - Activate FCI
    
- Run the following commands on different terminals:
    - Run P3 robot server
      ```
      mamba activate polymetis
      launch_robot.py robot_client=franka_hardware robot_client.executable_cfg.robot_ip=172.16.3.2 port=50051
      ```

    - Run P3 gripper server
      ```
      mamba activate polymetis
      launch_gripper.py gripper_client=franka_hand gripper.executable_cfg.robot_ip=172.16.3.2 port=50052
      ```

    - Run P4 robot server
      ```
      mamba activate polymetis
      launch_robot.py robot_client=franka_hardware robot_client.executable_cfg.robot_ip=172.16.4.2 port=50053
      ```

    - Run P4 gripper server
      ```
      mamba activate polymetis
      launch_gripper.py gripper_client=franka_hand gripper.executable_cfg.robot_ip=172.16.4.2 port=50054
      ``` -->

## Control robots directly from workstation PC

### Unlock robots, activate FCI and run robot servers
```
bash polymetis_scripts/start_servers.sh
```

### Lock the robots
```
bash polymetis_scripts/lock_robots.sh
```

### Activate environment
``` 
mamba activate robo
```

### Move robots
```
python move_robots.py <robots>
```
e.g
```
python move_robots.py p3 p4
```

## Gymnasium environment

Use the class ```RealRobotEnv``` in ```real_robot_env/real_robot_env.py```. The method ```__get_obs()``` can be used to modify the observation.

## Data collection using teleoperation

Data collection using teleoperation is implemented in the script `collect_data.py`. The core logic and user interface is in the class `DataCollectionManager`. This script uses [Hydra configs](https://hydra.cc/docs/intro/) and its automatic instantiation of objects to provide a general way to define differet lab environments. You can launch the data collection e.g. with:

```
python ./collect_data.py +collect_data=my_environment
```

`my_environment` is a main config file that specifies the environment that you are using. For more examples that you can use as reference to create config files, see the folder `configs/collect_data/`. 

### GELLO

If you want to use Gello for controlling the robot, check out this [repository](https://github.com/intuitive-robots/gello_software_irl). For instance, in the kitchen environment (Panda 102), you can use the following command after you started the Gello server:

```
python ./collect_data.py +collect_data=panda_102_gello
```

### Config Structure

The root folder `configs/` contains the folder `collect_data/` with main configuration files of the data collection script. Each config file in there specifies a lab environment, among other things this includes the teleoperation pairs and devices used for recording. It is recommended to import hardware files from the central folder `configs/hardware`, which allows to reuse hardware specific settings.

### Devices
  
**Manualy creating continuous and discrete devices**:

```python
from real_robot_env.robot.hardware_azure import Azure
from real_robot_env.robot.hardware_depthai import DepthAI
from real_robot_env.robot.hardware_realsense import RealSense
from real_robot_env.robot.hardware_gopro import GoPro
from real_robot_env.robot.hardware_audio import AudioInterface

# Discrete cameras: Azure, DethAI, and RealSense
azure_cameras = Azure.get_devices(amount)
dai_cameras = DepthAI.get_devices()
rs_cameras = RealSense.get_devices()

# Continuous devices: GoPro and AudioInterface
gopro_cameras = GoPro.get_devices()
audio_ifaces = AudioInterface.get_specific_devices(iface_name)

# If you do not know iface_name, you can search for it through
AudioInterface.print_found_devices()
```

**Handling lag in the teleoperation**:

Using slow discrete devices in the data collection loop can lead to a lag when teleoperating. Therefore, you might want to collect frames from discrete cameras asynchronously to the robot. This is handled in the `AsynchronousCamera` class. It acts as a `ContinuousCamera` wrapper for any `DiscreteCamera` that runs in a separate process:

```python
from real_robot_env.robot.hardware_cameras import AsynchronousCamera

# following example with a DepthAI camera:
async_cam = AsynchronousCamera[DepthAI](
    camera_class=DepthAI,
    # following parameters are from the DepthAI camera class
    device_id='18443010A1A7701200',
    name='top_cam',
    height=512,
    width=512,
    camera_type=DAICameraType.OAK_D_LITE
)
```

### Saved data

The following data is saved:

- Joint position and velocity for all leader and follower robots
- End effector position for all leader and follower robots
  - Has dimension 7, where first 3 is Cartesian position and last 4 is quaternion
- End effector velocity for all leader and follower robots
  - Has dimension 6, where first 3 is Cartesian velocity and last 3 is rotational velocity
- Gripper state of leader and follower robot
  - The state is binary (open or closed)
  - The threshold is set as max_width / 2
  - The state is -1 when closed and 1 when open
- A list of the timestamps at which data was collected
- Frames from each *discrete device*
- Full recordings from each *continuous device*

Note that some robots, e.g. Gello, do not provide all data categories. In such cases, the missing data categories are simply ignored.

### Replay collected data

- Using joint states: ``` python replay_data.py ```
    - Set `d` as the data directory to be replayed
- Using end effector states: ``` python replay_data_ee.py ```
    - Set `d` as the data directory to be replayed
