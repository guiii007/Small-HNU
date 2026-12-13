"""Reusable façade details. Every wall faces -Y in its local frame."""
from math import cos, pi, sin
from random import Random
from .mesh import mix, tint
from .paint import (BASE, BLUE, BRICK, CARVE, EDGE, GLASS, GOLD, IVORY,
                    JADE, JOINT, MINT, OXIDE, RED, STONE, WALL, WOOD)


def ashlar(g, width, base, height, rows, seed=358):
    rng = Random(seed)
    dz = height/rows
    for i in range(rows):
        x = -width/2
        while x < width/2-.01:
            w = min(width/2-x, (1.16 if i%2 and x==-width/2 else 2.32))
            g.block(x+w/2,-.008,base+i*dz+.016,w-.023,.024,dz-.024,tint(WALL,rng.uniform(.963,1.035)))
            x += w


def window(g, x, z, w, h, nx=4, nz=4, y=0, door=False, vent=False):
    """Recess shadow, masonry reveal, stained wooden lights and leadwork."""
    g.block(x,y-.027,z-.06,w+.15,.105,h+.12,JOINT)
    g.block(x,y-.08,z,w,.048,h,EDGE)
    g.block(x,y-.112,z+.055,w-.12,.025,h-.11,GLASS if not door else WOOD)
    if door:
        g.block(x,y-.135,z+h*.76,w-.12,.025,h*.22,GLASS)
        for side in (-1,1):
            for t in (.095,.435):
                g.block(x+side*w*.24,y-.154,z+t*h,w*.38,.022,.27*h,OXIDE)
                g.block(x+side*w*.24,y-.17,z+t*h+.065,w*.38-.12,.022,.27*h-.13,WOOD)
            g.block(x+side*.13,y-.218,z+h*.38,.052,.08,.37,GOLD)
    for i in range(nx+1):
        g.block(x+(i/nx-.5)*w,y-.14,z,.074 if i%2==0 else .039,.071,h,WOOD)
    for j in range(nz+1):
        g.block(x,y-.139,z+h*j/nz-.023,w,.067,.072 if j in (0,nz,nz-1) else .04,WOOD)
    if not vent:
        g.block(x,y-.087,z-.115,w+.26,.24,.11,STONE)
        if not door:
            g.block(x-w*.375,y-.131,z+h*.77,w*.21,.012,h*.18,'66757a')


def oculus(g, x, z, r, y=0, octagon=False, half=False):
    n = 8 if octagon else (14 if half else 28)
    phi = pi/8 if octagon else 0
    def path(rad, offset):
        return [(x+r*rad*cos(phi+i*pi*(1 if half else 2)/n), y-offset,
                 z+r*rad*sin(phi+i*pi*(1 if half else 2)/n)) for i in range(n+1)]
    g.face(path(.985,.065)[:n+int(half)],GLASS)
    for rad,offset,width,col in [(1.115,.06,.17,STONE), (1,.1,.105,EDGE),(.945,.123,.053,WOOD),
                                 (.36,.125,.07,EDGE)]:
        g.path(path(rad,offset),width*r,col)
    for i in range(5 if half else 8):
        t = pi*i/4
        g.beam((x+.36*r*cos(t),y-.125,z+.36*r*sin(t)),
               (x+.96*r*cos(t),y-.125,z+.96*r*sin(t)),.048*r,WOOD)
    if half:
        g.block(x,y-.132,z-.06,r*2.2,.15,.12,WOOD)
    else:
        g.block(x,y-.148,z-.35*r,.075,.07,.7*r,EDGE)


def bracket(g, x, y, z, scale=1):
    """Stacked corbels under a projecting red beam."""
    s = scale
    for i in range(3):
        w=(.34+.23*i)*s
        g.block(x,y-i*.075*s,z+i*.178*s,w,(.39+i*.12)*s,.16*s,BRICK)
        g.block(x,y-i*.075*s,z+(.126+i*.178)*s,w+.025,(.405+i*.12)*s,.038*s,IVORY)
        g.block(x,y-(.203+i*.135)*s,z+i*.178*s,w*.57,.035,.115*s,OXIDE)
    g.block(x,y-.18*s,z+.523*s,1.16*s,.82*s,.12*s,OXIDE)


def frieze(g, x, y, z, span, color=JADE):
    g.block(x,y,z,span,.28,.55,color)
    for h in (0,.51):
        g.block(x,y-.16,z+h,span,.095,.045,GOLD)
    g.block(x,y-.155,z+.114,span*.65,.05,.31,BLUE)
    g.block(x,y-.19,z+.173,span*.54,.045,.18,MINT)
    for t in [-1,1]:
        g.rod((x+t*span*.38,y-.15,z+.27),(x+t*span*.38,y-.22,z+.27),.108,GOLD,sides=4)


def stairs(g, width, y, height, steps, length, x=0):
    for j in range(steps):
        z = height*(j+1)/steps
        d = length*(steps-j)/steps
        g.block(x,y-d/2,0,width,d,z,BASE)
        g.block(x,y-d+.085,z-.052,width+.04,.225,.055,CARVE)
    for side in [-1,1]:
        u = x+side*(width/2+.115)
        g.beam((u,y-length,.112),(u,y,height+.55),.29,CARVE,.29)
        g.block(u,y,height,.35,.35,.79,CARVE)
        g.block(u,y,height+.7,.42,.42,.135,IVORY)
        for j in range(1,steps):
            h = (height+.5)*j/steps
            g.block(u,y-length+(j+.5)*length/steps,0,.24,length/steps+.01,h,CARVE)


def rail(g, x, y, z, width, count):
    for j in range(count+1):
        u = x-width/2+j*width/count
        g.block(u,y,z,.19,.23,.97,CARVE)
        g.block(u,y,z+.91,.23,.28,.12,IVORY)
        if j==count:
            continue
        w = width/count
        g.block(u+w/2,y,z,w,.15,.23,BASE)
        g.block(u+w/2,y,z+.7,w,.205,.13,CARVE)
        g.block(u+w/2,y,z+.805,w,.21,.045,IVORY)
        for sign in (-1,1):
            g.beam((u+.16,y,z+(.47+.24*sign)),(u+w-.16,y,z+(.47-.24*sign)),.087,CARVE)
