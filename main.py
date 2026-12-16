import pygame as pg

DARK, LIGHT = (101, 67, 33), (255, 253, 137)

class Piece:
    def __init__(self, colour):
        self.colour = colour
    
class Pawn(Piece):
    def __init__(self, rank, file, colour):
        self.rank = rank
        self.file = file
        self.__init__(self, colour)

def createBoard():
    global DARK, LIGHT
    
    xPos = 0
    yPos = 0
    for i in range(8):
        for j in range(8):
            colour = DARK if (i * 7 + j) % 2 == 1 else LIGHT
            rect = pg.Rect(xPos, yPos, 80, 80)
            pg.draw.rect(board, colour, rect)
            xPos += 80
        yPos += 80
        xPos = 0

pg.init()
board = pg.display.set_mode((640, 640))

run = True
while run:
    createBoard()
    
    for e in pg.event.get():
        if e.type == pg.QUIT:
            run = False

    pg.display.flip()
            
pg.quit()