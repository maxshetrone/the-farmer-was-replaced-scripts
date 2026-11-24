# Goes to targetX and targetY. Example: goto(5, 2) goes to x = 5 and y = 2
def goto(targetX, targetY):
	currentX, currentY = get_pos_x(), get_pos_y()
	while currentX < targetX:
		move(East)
		currentX += 1
	while currentX > targetX:
		move(West)
		currentX -= 1
	while currentY < targetY:
		move(North)
		currentY += 1
	while currentY > targetY:
		move(South)
		currentY -= 1

# moves the current drone back to (0, 0).
def go_home():
	goto(0, 0)
