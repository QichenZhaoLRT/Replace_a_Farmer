clear()
def till_carrot(x,y):
	return (x+y)%2!=0
	
while True:
	for x in range(get_world_size()):        
		for y in range(get_world_size()):   
			move(North)
			if till_carrot(x,y):
				harvest()
				till()
				plant(Entities.Carrot)
			if till_carrot(x,y)!=True:
				harvest()
				till()
				plant(Entities.Sunflower)
		move(East)