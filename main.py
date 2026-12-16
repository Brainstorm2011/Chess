import pygame as pg

pg.init()
screen = pg.display.set_mode((640, 640))

DARK, LIGHT = (0, 130, 163), (0, 190, 185)

HOME_ROW = ['R', 'N', 'B', 'K', 'Q', 'B', 'N', 'R']

bPawn = pg.image.load("blackPawn.png").convert_alpha()
wPawn = pg.image.load("whitePawn.png").convert_alpha()
bBishop = pg.image.load("blackBishop.png").convert_alpha()
wBishop = pg.image.load("whiteBishop.png").convert_alpha()
bRook = pg.image.load("blackRook.png").convert_alpha()
wRook = pg.image.load("whiteRook.png").convert_alpha()
bKnight = pg.image.load("blackKnight.png").convert_alpha()
wKnight = pg.image.load("whiteKnight.png").convert_alpha()
bQueen = pg.image.load("blackQueen.png").convert_alpha()
wQueen = pg.image.load("whiteQueen.png").convert_alpha()
bKing = pg.image.load("blackKing.png").convert_alpha()
wKing = pg.image.load("whiteKing.png").convert_alpha()

board = []

for i in range(8):
    board.append([])
    for j in range(8):
        if i == 0:
            board[i].append(HOME_ROW[j].lower())
        elif i == 1: 
            board[i].append("p")
        elif i == 6: 
            board[i].append("P")
        elif i == 7: 
            board[i].append(HOME_ROW[j])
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
            match square:
                case "p":
                    screen.blit(bPawn, ((squIdx * 80), (ranIdx * 80)))
                case "P":
                    screen.blit(wPawn, ((squIdx * 80), (ranIdx * 80)))
                case "b":
                    screen.blit(bBishop, ((squIdx * 80), (ranIdx * 80)))
                case "B":
                    screen.blit(wBishop, ((squIdx * 80), (ranIdx * 80)))
                case "r":
                    screen.blit(bRook, ((squIdx * 80), (ranIdx * 80)))
                case "R":
                    screen.blit(wRook, ((squIdx * 80), (ranIdx * 80)))
                case "n":
                    screen.blit(bKnight, ((squIdx * 80), (ranIdx * 80)))
                case "N":
                    screen.blit(wKnight, ((squIdx * 80), (ranIdx * 80)))
                case "q":
                    screen.blit(bQueen, ((squIdx * 80), (ranIdx * 80)))
                case "Q":
                    screen.blit(wQueen, ((squIdx * 80), (ranIdx * 80)))
                case "k":
                    screen.blit(bKing, ((squIdx * 80), (ranIdx * 80)))
                case "K":
                    screen.blit(wKing, ((squIdx * 80), (ranIdx * 80)))
                case _:
                    pass
    


run = True
while run:
    createBoard()
    
    drawPieces(screen, board)
    
    for e in pg.event.get():
        if e.type == pg.QUIT:
            run = False

    pg.display.flip()
            
pg.quit()