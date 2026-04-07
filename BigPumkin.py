clear()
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

			while get_pos_x() < x:
				move(East)
			while get_pos_x() > x:
				move(West)
			while get_pos_y() < y:
				move(North)
			while get_pos_y() > y:
				move(South)
			harvest()
			till()
while True:
	for x in range(get_world_size()):        
		for y in range(get_world_size()):   

			while get_pos_x() < x:
				move(East)
			while get_pos_x() > x:
				move(West)
			while get_pos_y() < y:
				move(North)
			while get_pos_y() > y:
				move(South)
			plant(Entities.Pumpkin)
			

	for i in range(5):	
		for x in range(get_world_size()):        
			for y in range(get_world_size()):   
	
				while get_pos_x() < x:
					move(East)
				while get_pos_x() > x:
					move(West)
				while get_pos_y() < y:
					move(North)
				while get_pos_y() > y:
					move(South)
					
				if can_harvest()==False:
					harvest()
					plant(Entities.Pumpkin)
	
	for i in range(5):
		do_a_flip()
				
	if can_harvest()==True:
		harvest()
	move_to(0,0)