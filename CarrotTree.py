clear()
def till_carrot(x,y):
	return (x+y)%2!=0

for x in range(get_world_size()):
		for y in range(get_world_size()):
			move(North)
			if till_carrot(x,y):
				harvest()
				till()
		move(East)		

while True:
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			move(North)
			
			if can_harvest():
				harvest()
			if till_carrot(x,y):
				harvest()
				plant(Entities.Carrot)
			else:
				harvest()
				plant(Entities.Tree)
		move(East)
