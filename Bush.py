clear()
while True:
	for x in range(get_world_size()):        
		for y in range(get_world_size()):   
			harvest()
			move(North)
		move(East)