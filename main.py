import pygame as pg

pg.init()
screen = pg.display.set_mode((640, 640))

DARK, LIGHT = (101, 67, 33), (255, 253, 137)

wPawn = pg.image.load("blackPawn.png").convert_alpha()
wPawn = pg.transform.scale(wPawn, (80, 80))

board = []

for i in range(8):
    board.append([])
    for j in range(8):
        if i == 1: 
            board[i].append("P")
        else:
            board[i].append("")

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
            pg.draw.rect(screen, colour, rect)
            xPos += 80
        yPos += 80
        xPos = 0
        
def drawPieces(screen, board):
    for ranIdx, rank in enumerate(board):
        for squIdx, square in enumerate(rank):
            if square == 'P':
                screen.blit(wPawn, ((squIdx * 80), (ranIdx * 80)))
    


run = True
while run:
    createBoard()
    
    drawPieces(screen, board)
    
    for e in pg.event.get():
        if e.type == pg.QUIT:
            run = False

    pg.display.flip()
            
pg.quit()