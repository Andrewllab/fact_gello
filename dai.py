#!/usr/bin/env python3

import cv2
import depthai as dai
import time


MXID = "1844301021D9BF1200"
MXID_side = "1844301071E7AB1200"

pipeline = dai.Pipeline()
camRgb = pipeline.create(dai.node.ColorCamera)
camRgb.setBoardSocket(dai.CameraBoardSocket.CAM_A)
camRgb.setResolution(dai.ColorCameraProperties.SensorResolution.THE_1080_P)
# camRgb.setInterleaved(False)
camRgb.setFps(200)

xoutRgb = pipeline.create(dai.node.XLinkOut)
xoutRgb.setStreamName("rgb")
camRgb.video.link(xoutRgb.input)

device_info = dai.DeviceInfo(MXID)

pipeline2 = dai.Pipeline()
camRgb2 = pipeline2.create(dai.node.ColorCamera)
camRgb2.setBoardSocket(dai.CameraBoardSocket.CAM_A)
camRgb2.setResolution(dai.ColorCameraProperties.SensorResolution.THE_1080_P)
# camRgb2.setInterleaved(False)
camRgb2.setFps(200)

xoutRgb2 = pipeline2.create(dai.node.XLinkOut)
xoutRgb2.setStreamName("rgb2")
camRgb2.video.link(xoutRgb2.input)

device_info2 = dai.DeviceInfo(MXID_side)

# device = dai.Device(pipeline, device_info)

# Create pipeline
# pipeline = dai.Pipeline()

# # Define sources and outputs
# monoLeft = pipeline.create(dai.node.MonoCamera)
# monoRight = pipeline.create(dai.node.MonoCamera)
# xoutLeft = pipeline.create(dai.node.XLinkOut)
# xoutRight = pipeline.create(dai.node.XLinkOut)

# xoutLeft.setStreamName('left')
# xoutRight.setStreamName('right')

# Properties
# monoLeft.setBoardSocket(dai.CameraBoardSocket.LEFT)
# monoLeft.setResolution(dai.MonoCameraProperties.SensorResolution.THE_400_P)
# monoRight.setBoardSocket(dai.CameraBoardSocket.RIGHT)
# monoRight.setResolution(dai.MonoCameraProperties.SensorResolution.THE_400_P)
# monoLeft.setFps(200)
# monoRight.setFps(200)

# Linking
# monoRight.out.link(xoutRight.input)
# monoLeft.out.link(xoutLeft.input)

# Connect to device and start pipeline
with dai.Device(pipeline2, device_info2) as device2:
    with dai.Device(pipeline, device_info) as device:

        # Output queues will be used to get the grayscale frames from the outputs defined above
        # qLeft = device.getOutputQueue(name="left", maxSize=4, blocking=False)
        # qRight = device.getOutputQueue(name="right", maxSize=4, blocking=False)
        qMe = device.getOutputQueue(name="rgb", maxSize=1, blocking=False)
        qMe2 = device2.getOutputQueue(name="rgb2", maxSize=1, blocking=False)
        startTime = time.monotonic()
        counter = 0
        fps = 0

        while True:
            # Instead of get (blocking), we use tryGet (non-blocking) which will return the available data or None otherwise
            # inLeft = qLeft.get()
            # inRight = qRight.get()
            inMe = qMe.get()
            inMe2 = qMe2.get()


            cv2.imshow("1", inMe.getCvFrame())
            cv2.imshow("2", inMe2.getCvFrame())
            # cv2.imshow("left", inLeft.getCvFrame())
            # cv2.imshow("right", inRight.getCvFrame())

            if cv2.waitKey(1) == ord('q'):
                break
            
            counter+=1
            current_time = time.monotonic()
            if (current_time - startTime) > 1 :
                fps = counter / (current_time - startTime)
                counter = 0
                startTime = current_time   
            print(f"FPS={fps:.2f}")