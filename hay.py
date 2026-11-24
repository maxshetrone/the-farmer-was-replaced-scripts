from utils import goto

# for farming hay without extra drones
def farm_hay():
    goto(0, 0)
    world_size = get_world_size()
    for x in range(world_size):
        for y in range(world_size):
            if can_harvest():
                harvest()
            move(North)
        move(East)

# for farming hay with extra drones
def farm_hay_extra_drones():
    world_size = get_world_size()
    for _ in range(world_size):
        if can_harvest():
            harvest()
            move(North)