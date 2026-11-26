from utils import goto

# for farming wood without extra drones
def farm_wood():
    goto(0, 0)
    world_size = get_world_size()
    for x in range(world_size):
        for y in range(world_size):
            def is_even(n):
                return n % 2 == 0

            curX = get_pos_x()
            curY = get_pos_y()

            if is_even(curX):
                plant(Entities.Tree)
            else:
                plant(Entities.Bush)

            if is_even(curY) + 1:
                plant(Entities.Bush)
            else:
                plant(Entities.Tree)
            
            if can_harvest():
                harvest()

            move(North)
        move(East)