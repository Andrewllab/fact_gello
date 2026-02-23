# Notes

## Starting Positions

Right Panda: [-0.1382, -0.0108, -0.0501, -2.0763,  0.0351,  2.0216, -0.9275]
Left Panda: [0.2719, -0.5165, 0.2650, -1.6160, -0.0920, 1.6146, -1.9760]

## Commands

*Offsets Left*
python scripts/gello_get_offset.py --start-joints 0 0.3513 0 -2.7566 0 3.1154 -2.3368 --joint-signs 1 -1 1 -1 1 1 1 --port /dev/serial/by-id/usb-FTDI_USB__-__Serial_Converter_FT94ER3L-if00-port0

*Offsets Right*:
python scripts/gello_get_offset.py --start-joints 0 0.3513 0 -2.7566 0 3.1154 -2.3368 --joint-signs 1 -1 1 1 1 1 1 --port /dev/serial/by-id/usb-FTDI_USB__-__Serial_Converter_FT94EVRT-if00-port0

*Start Gello server*
python experiments/launch_gello_server.py

*Collect data*
python ./collect_data_gello.py

*Replay data*
python ./replay_data_gello.py

*Start node server*:
python experiments/launch_nodes.py --robot=panda --robot-ip=10.10.10.110

*Start Gello*:
python experiments/run_env.py --agent=gello

## Bimanual

*Start Gello server*
python experiments/launch_gello_server.py --mode bimanual

*Collect data1
python ./collect_data_bimanual_gello.py

*Start node server*
python experiments/launch_nodes.py --robot=bimanual_panda --robot-ip=10.10.10.110

*Gello start*
python experiments/run_env.py --agent=gello --bimanual

## Reset Poses

Normal pose for kitchen robot: [0.2719, -0.5165, 0.2650, -1.6160, -0.0920, 1.6146, -1.9760]
Pose where the arm is stretched up: [-0.0040, -0.1455, -0.0226, -0.9075, -0.0373,  0.8547, -2.4134]
Pose where the arm is bend down to the table: [0,  0.3513,  0, -2.7566, 0,  3.1154, -2.3368]

