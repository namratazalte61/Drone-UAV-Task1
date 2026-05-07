from dronekit import connect, VehicleMode
import time

vehicle = connect('127.0.0.1:14550', wait_ready=True)

print("Arming motors")
vehicle.mode = VehicleMode("GUIDED")
vehicle.armed = True

while not vehicle.armed:
    time.sleep(1)

print("Taking off")
vehicle.simple_takeoff(10)

time.sleep(10)

print("Landing")
vehicle.mode = VehicleMode("LAND")

vehicle.close()