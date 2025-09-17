import pygame as pp
pp.init()

screen=pp.display.set_mode((400,400))
pp.display.set_caption("basic")
run=True
while run:
    for event in pp.event.get():
        if event.type == pp.QUIT:
            run=False