"""Hunan University auditorium. Local -Y is the west entrance.
The annotated sources are in references/buildings/auditorium.
"""
from math import cos, pi, sin
from .walls import ashlar, bracket, frieze, oculus, rail, stairs, window
from .roofs import roofs
from .paint import (BASE, BRICK, CARVE, EDGE, GOLD, IVORY, JADE, JOINT,
                    OXIDE, PIPE, RED, STONE, WALL, WOOD)

END_W = 28.32
END_Y = 23.12
SIDE_X = 11.76
BAY = 3.22
DECK = .93


def masses(g):
    g.part('01 · Buff masonry')
    g.block(0,0,0,SIDE_X*2,29.44,11.14,WALL)
    for sign in [-1,1]:
        g.block(0,sign*(END_Y-4.24),0,END_W,8.48,11.16,JOINT)
        g.block(0,sign*(END_Y-4.24),0,END_W+.19,8.58,.58,BASE)
        g.block(0,sign*(END_Y-4.24),.58,END_W+.24,8.68,.125,CARVE)
        with g.frame((0,sign*END_Y,0),0 if sign<0 else pi):
            ashlar(g,END_W,.715,10.49,11)
            for s in [-1,1]:
                with g.frame((s*END_W/2,4.24,0),s*pi/2):
                    ashlar(g,8.48,.715,10.49,11)
                    for x in (-3.15,-1.06,1.06,3.15):
                        window(g,x,9.32,1.26,.57,3,1,vent=True)
                    g.rod((0,-.02,5.15),(0,-.13,5.15),1.69,STONE,sides=32)
                    g.rod((0,-.13,5.15),(0,-.15,5.15),1.54,WALL,sides=32)
                    oculus(g,0,5.15,.89,-.14)
                    for x in (-4.02,4.02):
                        g.block(x,-.05,.7,.42,.16,9.4,STONE)
                    g.block(0,-.12,10.27,8.5,.28,.39,JADE)
                    for i in [-1,0,1]:
                        frieze(g,i*2.8,-.19,10.14,2.8)
                    for x in (-3.99, -1.4, 1.4, 3.99):
                        bracket(g,x,-.34,10.37)
                with g.frame((s*13,8.48,0),pi):
                    ashlar(g,2.32,.71,10.5,11)
    g.part('02 · Clerestory')
    g.block(0,0,11.07,18.02,39.06,5.07,IVORY)
    g.block(0,0,11.01,23.88,29.48,.23,OXIDE)
    for sign in [-1,1]:
        g.block(0,sign*18.91,11.01,28.6,8.74,.2,OXIDE)
        g.block(0,sign*18.86,11.16,25.6,5.36,.74,WOOD)
    for side in [-1,1]:
        with g.frame((side*9.01,0,0),side*pi/2):
            for i in range(-5,6):
                oculus(g,2.96*i,14.03,.737,half=True)
            for i in range(-6,6):
                x = 2.96*(i+.5)
                g.block(x,-.05,13.8,.23,.16,1.75,OXIDE)
                bracket(g,x,-.27,14.82,.88)
                frieze(g,x,-.16,15.3,2.96)
        with g.frame((0,side*19.53,0),0 if side<0 else pi):
            for i in range(-2,3):
                oculus(g,i*3.12,14.04,.76,half=True)
            for i in range(-3,3):
                bracket(g,(i+.5)*3.12,-.27,14.84)
            g.block(0,-.08,15.42,18.22,.26,.28,OXIDE)
            for x in (-7.8,-4.68,-1.56,1.56,4.68,7.8):
                g.beam((x,-.31,15.08),(x,-2.42,15.59),.2,BRICK,.24)


def portal(g):
    g.part('07 · West | stone steps')
    with g.frame((0,-END_Y,0)):
        g.block(0,-1.98,0,18.72,4.05,DECK,BASE)
        g.block(0,-2,DECK-.11,18.8,4.11,.12,CARVE)
        stairs(g,18.3,-4,DECK,6,2.22)
        for i in [-1,1]:
            g.block(9.24*i,-2,DECK,.26,3.92,.38,CARVE)
            for j in range(2):
                oculus(g,i*11.65,3.17+j*3.6,.975,octagon=True)
            for k in range(4):
                window(g,i*(3.91+k*2.55),9.41,1.31,.54,3,1,vent=True)
            g.block(i*13.86,-.04,.71,.38,.17,9.74,STONE)
            g.block(i*2.13,-.09,8.53,.19,.24,4.9,STONE)
            for k in range(3):
                frieze(g,i*(4.46+3.72*k),-.19,10.29,3.72)
            for x in (2.85,6.32,10.16,13.7):
                bracket(g,i*x,-.34,10.42)
            g.block(i*8.02,-.22,7.69,.12,.15,2.78,PIPE)
        g.part('08 · West | roundel & arches')
        g.block(0,1.63,10.83,4.75,3.84,2.87,STONE)
        g.block(0,-.215,9.01,4.67,.31,4.55,STONE)
        oculus(g,0,10.64,1.08,-.37)
        window(g,0,2.17,1.98,2.01,5,4)
        for side in (-1,1):
            u = 5.7*side
            # Shaded architrave around the inner wooden doors.
            arc = [(u+1.72*cos(i*pi/16),3.5+1.72*sin(i*pi/16)) for i in range(17)]
            g.panel([(u-1.72,DECK),(u+1.72,DECK),*arc],-.067,EDGE)
            g.path([(u+1.72,-.14,DECK)]+[(x,-.14,z) for x,z in arc]+
                   [(u-1.72,-.14,DECK)],.205,STONE)
            window(g,u,DECK+.025,2.03,3.29,2,1,-.08,door=True)
            g.block(u,-.24,4.65,.69,.12,.285,JADE)
            for j in (-1,0,1):
                g.block(u+.15*j,-.312,4.73,.075,.035,.089,GOLD)
        g.part('09 · West | vermilion portico')
        g.block(0,-1.66,6.28,17.35,3.45,.17,WOOD)
        for i in range(-15,16):
            g.block(.55*i,-1.69,6.2,.092,3.25,.105,BRICK)
        for sign in [-1,1]:
            g.block(sign*8.57,-1.69,5.85,.42,3.34,.36,OXIDE)
            g.block(sign*8.57,-1.69,5.93,.44,3.35,.048,GOLD)
            for x in [2.62,6.3,9.61,13.33]:
                g.beam((sign*x,-.21,10.71),(sign*x,-1.37,11.16),.146,OXIDE)
            for x in [11.65,13.62]:
                g.block(sign*x,-.082,8.26,1.17,.091,.079,STONE)
        for i in [-1.5,-.5,.5,1.5]:
            x = 5.72*i
            y = -3.18
            g.column(x,y,DECK,.5,.12,BASE,sides=16)
            g.column(x,y,DECK+.12,.433,.13,CARVE,.37,16)
            g.column(x,y,DECK+.25,.362,4.58,RED,.31,20)
            for z, radius, height, color in [(1.18,.37,.093,OXIDE),(5.46,.35,.085,GOLD),
                                              (5.545,.39,.158,OXIDE),(5.7,.43,.07,GOLD)]:
                g.column(x,y,z,radius,height,color,sides=16)
            g.block(x,y+1.34,5.68,.36,3.45,.37,OXIDE)
            bracket(g,x,y,5.56,1.22)
            for sign in [-1,1]:
                g.beam((x+sign*.13,y,5.08),(x+sign*1.12,y,5.75),.16,BRICK,.19)
                g.beam((x+sign*.19,y-.09,5.11),(x+sign*1.12,y-.09,5.785),.07,GOLD)
        for x in (-5.72,0,5.72):
            frieze(g,x,-3.18,5.68,5.72,OXIDE)
            g.block(x,-3.14,6.2,5.76,.45,.14,BRICK)
        for side in [-1,1]:
            g.block(side*2.35,-.388,9.1,.14,.132,4.29,IVORY)
            g.block(side*1.99,-.43,12.26,.19,.14,.8,OXIDE)
            g.beam((side*1.91,-.43,12.27),(side*2.43,-.47,13.12),.11,GOLD)
        for x in (-2,0,2):
            bracket(g,x,-.49,12.96)
        frieze(g,0,-.51,13.41,4.78)


def east(g):
    g.part('10 · East | raised terrace')
    with g.frame((0,END_Y,0),pi):
        g.block(0,-1.48,0,18.85,3.14,6.39,WALL)
        with g.frame((0,-3.05,0)):
            g.block(0,-1.56,0,19.18,3.26,1.24,BASE)
            g.block(0,-1.62,1.21,19.35,3.3,.12,CARVE)
            ashlar(g,18.85,1.33,4.9,5)
            for i in range(-2,3):
                window(g,i*1.44,2.22,.82,2.84,2,5)
            for k in (-1,1):
                oculus(g,k*6.84,3.78,.96,octagon=True)
                stairs(g,3.32,-3.19,1.33,8,2.62,k*6.88)
                rail(g,k*9.02,-3,1.33,.96,1)
            rail(g,0,-3,1.33,9.5,6)
            frieze(g,0,-.14,5.57,18.93)
        for k in (-1,1):
            for z in (3.2,6.8):
                oculus(g,12.51*k,z,.78,octagon=True)
            window(g,k*10.65,.14,1.51,2.75,2,1,door=True)
        for i in range(-4,5):
            window(g,i*2.96,9.34,1.29,.56,3,1,vent=True)
            frieze(g,i*2.96,-.16,10.23,2.96)
            bracket(g,i*2.96,-.31,10.52)


def sides(g):
    for s in [-1,1]:
        g.part('11 · Long walls | nine bays')
        with g.frame((s*SIDE_X,0,0),s*pi/2):
            g.block(0,-.185,0,29.07,.44,.66,BASE)
            g.block(0,-.213,.62,29.1,.53,.13,CARVE)
            for i in range(-4,5):
                x = BAY*i
                g.part('11 · Long walls | nine bays')
                g.block(x,-.132,4.34,BAY,.28,.96,STONE)
                window(g,x,5.43,2.15,2.45,6,5)
                window(g,x,9.06,1.05,.55,3,1,vent=True)
                frieze(g,x,-.28,10.08,BAY)
                if abs(i)==2:
                    g.part('12 · Side entries | canopies')
                    window(g,x,.66,1.85,3.68,2,1,-.14,door=True)
                    g.block(x,-.92,4.32,2.54,1.88,.78,CARVE)
                    g.block(x,-.97,5.04,2.65,1.97,.15,IVORY)
                    g.block(x,-.97,4.42,2.6,1.94,.11,BASE)
                    g.rod((x,-1.79,4.8),(x,-1.9,4.8),.17,GOLD)
                    for side in [-1,1]:
                        g.block(x+.89*side,-1.895,4.6,.43,.095,.37,STONE)
                        g.block(x+.89*side,-1.971,4.66,.29,.08,.21,BASE)
                    g.block(x,-.98,0,3.08,1.96,.67,CARVE)
                    stairs(g,2.98,-1.88,.67,4,1.41,x)
                else:
                    window(g,x,1.55,2.15,2.55,6,5)
            g.part('13 · Pilasters & drainage')
            for i in range(-5,5):
                x = BAY*(i+.5)
                g.column(x,-.19,.63,.42,9.72,STONE,.356,14)
                g.column(x,-.19,10.14,.47,.22,CARVE)
                bracket(g,x,-.59,10.24,1.18)
                if i in [-5,-3,0,2,4]:
                    g.column(x,-.68,.15,.071,10.52,PIPE,sides=7)
                    g.beam((x,-.68,10.67),(x,-1.41,11.34),.136,PIPE)
                    for h in [1.05,5.26,9.52]:
                        g.column(x,-.68,h,.092,.12,JADE)
            g.part('14 · Side balustrades')
            rail(g,0,-1.02,.65,8.64,7)
            for k in (-1,1):
                rail(g,k*11.22,-1.02,.18,5.83,4)


def auditorium(g):
    g.select('Auditorium','01 · Buff masonry')
    masses(g)
    portal(g)
    east(g)
    sides(g)
    roofs(g)
