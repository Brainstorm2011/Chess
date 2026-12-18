import pygame as pg

pg.init()

font = pg.font.SysFont(None, 40)

screen = pg.display.set_mode((680, 680))

DARK, LIGHT, WHITE = (0, 130, 163), (0, 190, 185), (255, 255, 255)

HOME_ROW = ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']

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

def createBoard():
    global DARK, LIGHT, WHITE
    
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
    
    xPos = 30
    yPos = 645
    
    files = 'abcdefgh'
    for char in files:
        text = font.render(char, True, WHITE)
        screen.blit(text, (xPos, yPos))
        xPos += 80
    
    xPos = 650
    yPos = 30
        
    ranks = '87654321'
    for char in ranks:
        text = font.render(char, True, WHITE)
        screen.blit(text, (xPos, yPos))
        yPos += 80
        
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

def getMove():
    global board, turn, run
    move = input(f"Enter the algebraic notation for piece movement for {'white' if turn % 2 == 1 else 'black'}'s turn including starting square i.e. Ng1f3: ")
    if move == "skip":
        turn += 1
    if move == "end":
        run = False
    if len(move) != 5:
        print("Not a valid move")
        getMove(turn)
        return False
    piece, start, end = [move[0], move[1] + move[2], move[3] + move[4]]
    if turn % 2 == 1:
        piece = piece.upper()
    else:
        piece = piece.lower()
    if len(start) != 2 or checkStart(piece, start):
        print("Not a valid location for that piece")
        getMove(turn)
        return False
    if len(start) != 2 or checkEnd(piece, start, end):
        print("Not a valid location for that piece")
        getMove(turn)
        return False

def checkStart(piece, start):
    global board
    r, f = start[0], int(start[1])
    letters = 'abcdefgh'
    r = letters.index(r)
    if board[8 - f][r] == piece:
        return False
    else:
        return True
    
def checkEnd(piece, start, end):
    global board
    r1, f1 = start[0], int(start[1])
    letters = 'abcdefgh'
    r1 = letters.index(r1)
    r2, f2 = end[0], int(end[1])
    r2 = letters.index(r2)
    movePossible = True
    match piece.lower():
        case 'p':
            movePossible = checkPawn(r1, f1, r2, f2)
        case 'r':
            movePossible = checkRook(r1, f1, r2, f2)
        case 'n':
            movePossible = checkKnight(r1, f1, r2, f2)
        case 'b':
            movePossible = checkBishop(r1, f1, r2, f2)
        case 'q':
            movePossible = checkQueen(r1, f1, r2, f2)
        case 'k':
            movePossible = checkKing(r1, f1, r2, f2)
        case _:
            pass
    if movePossible:
        board[8 - f2][r2] = board[8 - f1][r1]
        board[8 - f1][r1] = ''
    else:
        return True
    
def checkPawn(r1, f1, r2, f2):
    global board, turn
    parity = 1 if turn % 2 == 1 else -1
    if r1 == r2 and board[8 - f2][r2] == '':
        if f1 + (1 * parity) == f2:
            return True
        else: 
            if f1 == (4.5 - (2.5 * parity)) and f1 + (2 * parity) == f2:
                if turn % 2 == 1:
                    if board[8 - f2][r2].isupper():
                        return False
                else:
                    if board[8 - f2][r2].islower():
                        return False
                return True
            else:
                return False
    else: 
        if board[8 - f2][r2] != '':
            if f1 + (1 * parity) == f2 and (r1 + 1 == r2 or r1 - 1 == r2):
                return True
            else:
                return False
        else:
            return False
        
def checkRook(r1, f1, r2, f2):
    global board, turn
    whiteTurn = (turn % 2 == 1)

    if (r1 == r2) == (f1 == f2):
        return False
    if r1 == r2:
        fStep = 1 if f2 > f1 else -1
        for k in range(1, abs(f2 - f1)):
            row = 8 - (f1 + k * fStep)
            if board[row][r1] != "":
                return False
    else:
        row = 8 - f1
        rStep = 1 if r2 > r1 else -1
        for k in range(1, abs(r2 - r1)):
            col = r1 + k * rStep
            if board[row][col] != "":
                return False
            
    destPiece = board[8 - f2][r2]
    if destPiece != "":
        if destPiece.isupper() == whiteTurn:
            return False

    return True

def checkKnight(r1, f1, r2, f2):
    global board, turn
    if abs(r2 - r1) > 2 or abs(f2 - f1) > 2:
        return False
    if abs(r2 - r1) == abs(f2 - f1):
        return False
    if r1 == r2 or f1 == f2:
        return False
    if turn % 2 == 1:
        if board[8 - f2][r2].isupper():
            return False
    else:
        if board[8 - f2][r2].islower():
            return False
    return True

def checkBishop(r1, f1, r2, f2):
    global board, turn
    dr = r2 - r1
    df = f2 - f1
    if abs(dr) != abs(df) or dr == 0:
        return False
    xStep = 1 if df > 0 else -1
    yStep = 1 if dr > 0 else -1
    for i in range(1, abs(dr)):
        col = r1 + i * yStep
        row = 8 - (f1 + i * xStep)
        if board[row][col] != "":
            return False
    if turn % 2 == 1:
         if board[8 - f2][r2].isupper():
              return False
    else:
         if board[8 - f2][r2].islower():
             return False
    return True

def checkQueen(r1, f1, r2, f2):
    return checkRook(r1, f1, r2, f2) or checkBishop(r1, f1, r2, f2)

def checkKing(r1, f1, r2, f2):
    global board, turn
    dr = abs(r2 - r1)
    df = abs(f2 - f1)
    if dr > 1 or df > 1 or (dr == 0 and df == 0):
        return False
    if turn % 2 == 1:
        if board[8 - f2][r2].isupper():
            return False
        else:
            if board[8 - f2][r2].islower():
                return False
            
    return True

turn = 1

run = True

createBoard()
drawPieces(screen, board)
pg.display.flip()

while run:
    getMove()
    
    createBoard()
    drawPieces(screen, board)
    
    pg.display.flip()
    
    for e in pg.event.get():
        if e.type == pg.QUIT:
            run = False
            
    turn += 1

    pg.display.flip()
            
pg.quit()