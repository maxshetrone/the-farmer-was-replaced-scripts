from hay import farm_hay_extra_drones
from utils import goto

goto(0, 0)
while True:
    if spawn_drone(farm_hay_extra_drones):
        move(East)