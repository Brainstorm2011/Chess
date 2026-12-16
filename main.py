import pygame as pg

pg.init()
board = pg.display.set_mode((640, 640))

run = True
while run:
    for e in pg.event.get():
        if e.type == pg.QUIT:
            run = False
            
pg.quit()