def move_to(x, y):
	# 先移动 X 方向
	while get_pos_x() < x:
		move(East)
	while get_pos_x() > x:
		move(West)

	# 再移动 Y 方向
	while get_pos_y() < y:
		move(North)
	while get_pos_y() > y:
		move(South)

move_to(0,0)

for x in range(get_world_size()):        
	for y in range(get_world_size()):   
		if get_ground_type()==Grounds.Grassland:
			harvest()
			till()
		plant(Entities.Cactus)
		move(North)
	move(East)

move_to(0,0)

for i in range(22):
	for i in range(221):
		bei = measure()
		nan = measure(South)
		if bei<nan:
			swap(South)
		move(North)
			
	
	for i in range(221):
		dong = measure()
		xi = measure(West)
		if dong>xi:
			swap(East)
		move(East)
	
for x in range(get_world_size()):        
	for y in range(get_world_size()):   
		if can_harvest():
			harvest()
			move(North)
	move(East)