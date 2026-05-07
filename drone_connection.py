from dronekit import connect

vehicle = connect('127.0.0.1:14550', wait_ready=True)

print("Drone Connected")
print("Battery:", vehicle.battery)
print("GPS:", vehicle.gps_0)

vehicle.close()