import time as t
import pygame

pygame.init()
f = open("f.txt","w")
WIDTH, HEIGHT = 1100, 1100
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
cell_size = 50
matrix = []
zeros = []
for i in range (0,21):
	zeros.append(0)
for i in range(0,43):
	matrix.append(zeros)
fon_top = pygame.image.load("fon_top.png")
fon_top = pygame.transform.scale(fon_top,(1100,150))
clear = pygame.image.load("clear.png")
clear = pygame.transform.scale(clear,(200,150))
rect_clear = clear.get_rect()
rect_clear.topleft = 670,0
pause = pygame.image.load("pause.png")
pause = pygame.transform.scale(pause,(210,150))
rect_pause = pause.get_rect()
rect_pause.topleft = 120,0
rows = len(matrix)
cals = len(matrix[0])
def draw(screen,matrix):
	for y, row in enumerate(matrix):
		for x,value in enumerate(row):
			if value ==0:
				rect_empty = pygame.Rect(x*cell_size,y*cell_size,cell_size,cell_size)
				pygame.draw.rect(screen,(0,0,0),(10+x*cell_size,y*cell_size,cell_size,cell_size))
			if value ==1:
				rect = pygame.Rect(10+x*cell_size,y*cell_size,cell_size,cell_size)
				pygame.draw.rect(screen,(255,255,255),(10+x*cell_size,y*cell_size,cell_size,cell_size))
				pygame.draw.rect(screen, (150, 110, 50), rect, 10)
			if value ==2:
				rect_gray = pygame.Rect(10+x*cell_size,y*cell_size,cell_size,cell_size)
				pygame.draw.rect(screen,(100,100,100),(10+x*cell_size,y*cell_size,cell_size,cell_size))
				pygame.draw.rect(screen, (50, 50, 10), rect_gray, 10)
for row in matrix:
	print(*row)
print(" ")
def update_matrix(matrix):
	occup = set()
	new_matrix = [row[:] for row in matrix]
	for row in range(rows-2,-1,-1):
		for cal in range(cals):
			if matrix[row][cal] != 1:
				continue
			if (matrix[row+1][cal] == 0 and(row+1, cal) not in occup and new_matrix[row+1][cal] == 0):
				new_matrix[row+1][cal] = 1
				new_matrix[row][cal] = 0
				occup.add((row+1,cal))
				continue
			elif (cal < cals-1 and matrix[row+1][cal+1] == 0 and (row+1, cal+1) not in occup and new_matrix[row+1][cal+1] == 0):
				new_matrix[row+1][cal+1] = 1
				new_matrix[row][cal] = 0
				occup.add((row+1,cal+1))
				continue
			elif (cal > 0 and matrix[row+1][cal-1] == 0 and (row+1, cal-1) not in occup and new_matrix[row+1][cal-1] == 0):
				new_matrix[row+1][cal-1] = 1
				new_matrix[row][cal] = 0
				occup.add((row+1,cal-1))
				continue
	return new_matrix
running = True
clicked = False
paused = False
stop_unstop = 0
while running:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False
		elif event.type == pygame.MOUSEBUTTONDOWN:
			x, y = event.pos
			if y < 150 and not rect_clear.collidepoint(x,y) and not rect_pause.collidepoint(x,y):
				continue
			col = x// cell_size
			row = y // cell_size
			if 0 <= row < rows and 0 <= col < cals:
					if matrix[row][col] ==1:
						matrix[row][col] =2
						clicked = True
					elif matrix[row][col] ==0:
						matrix[row][col] =1
						clicked = True
					elif matrix[row][col] ==2:
						matrix[row][col] =0
						clicked = True
			if rect_clear.collidepoint(x,y):
				matrix = []
				for i in range(0,21):
					matrix.append(zeros)
			if rect_pause.collidepoint(x,y):
				paused = not paused
			else:
				continue
	if not clicked and not paused:
		matrix = update_matrix(matrix)
	if clicked:
		clicked = False
	draw(screen,matrix)
	screen.blit(fon_top,(0,0))
	screen.blit(clear,rect_clear)
	screen.blit(pause,rect_pause)
	pygame.display.flip()
	clock.tick(120)