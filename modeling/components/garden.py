"""A scenic interpretation of the hardscape and woods; not a surveyed site plan."""
from math import cos, pi, sin
from random import Random
from .mesh import tint, walls
from .plants import GROVES, blob, hedgerow, shrub, tree, tuft
from .street import street

LAWN = '90ae47'
CURB = 'dac7a2'
STONE = 'd4bd9f'
ASPHALT = '969690'


def terrace(g, w, d, r, bottom, z, color, steps=10):
    outline = []
    for i,(sx,sy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
        for j in range(steps+1):
            t = (i+j/steps)*pi/2
            outline.append(((w/2-r)*sx+r*cos(t),(d/2-r)*sy+r*sin(t)))
    n = len(outline)
    g.mesh([(x,y,h) for h in (bottom,z) for x,y in outline],
           walls(n)+[tuple(range(n,2*n)),tuple(reversed(range(n)))],color)


def plaza(g,rng):
    g.part('Plinth · garden edge')
    with g.frame((0,-1,0)):
        for w,d,r,b,z,tone in [
            (65.4,90,14,-2.56,-2.38,'89502c'),(66.2,90.8,14.4,-2.38,-2.1,'bb743d'),
            (65.9,90.5,14.3,-2.1,-.64,'925438'),(66,90.6,14.35,-1.14,-1.02,'d59550'),
            (66.1,90.7,14.38,-.64,-.36,'d4904c'),(66.4,91,14.52,-.36,-.26,'607639'),
            (66.4,91,14.52,-.26,-.085,LAWN),
            (53.4,78.5,12,-.085,-.068,CURB),(52.8,77.9,11.7,-.068,-.055,ASPHALT),
            (52.2,77.3,11.4,-.055,-.05,'f0d08a'),(52,77.1,11.3,-.05,-.045,ASPHALT),
            (42.2,66.9,6.2,-.045,-.039,'f7e1b8'),(41.94,66.64,6.07,-.039,-.035,ASPHALT),
            (41,65.7,5.6,-.035,-.01,CURB),(40.3,65,5.25,-.01,-.006,STONE)]:
            terrace(g,w,d,r,b,z,tone)
    g.part('Court · pale stone')
    # Joint lines and larger dressed stones on the ceremonial approach.
    for sign in (-1,1):
        for i in range(24):
            y = (i-11.5)*2.32
            for j in range(3):
                x = sign*(14.45+2.2*j)
                g.block(x,y,-.008,2.176,2.296,.009,tint(STONE,rng.uniform(.93,1.055)))
        g.block(sign*19.52,-1,.002,.185,54,.006,'ae937a')
        g.block(sign*19.14,-1,.002,.066,54,.006,'b39d82')
        g.block(sign*9.37,-30.25,.003,.16,5.76,.006,'aa7d5a')
        for j in range(9):
            g.block(sign*(11.5+j*.91),-29.38,.002,.06,4.24,.008,CURB)
    g.block(0,-30.77,-.009,22,5.3,.012,'b6a28a')
    for i in range(6):
        for j in range(-6,7):
            g.block(1.65*j,-28.55-i*.86,0,1.622,.834,.009,tint('e1cdb0',rng.uniform(.95,1.036)))
    for y in [-32.93,-32.68,-29.46]:
        g.block(0,y,.011,18.66,.096,.01,'b4926d')
    for i in range(-5,6):
        g.block(i*.58,-36.6,-.038,.28,4.51,.012,'e6dbc2')
    for i in range(-7,8):
        for sign in (-1,1):
            g.block(sign*23.36,i*3.67,-.047,.108,1.34,.017,'eee3c7')
    g.block(0,-42.62,-.082,7.26,6.28,.06,'b8825b')
    for j in (-1,1):
        g.block(j*3.56,-42.62,-.041,.19,6.28,.033,CURB)
    g.block(0,40.85,-.082,7.26,5.18,.06,'b8825b')


def beds(g, rng):
    for sx in [-1,1]:
        for sy in [-1,1]:
            g.part('Courtyard beds')
            with g.frame((sx*15.7,sy*18.84,0)):
                terrace(g,2.64,10.09,1.1,-.011,.15,CURB,4)
                terrace(g,2.37,9.79,.98,.15,.18,LAWN,4)
            with g.frame((sx*13.35,sy*24.68,0)):
                terrace(g,6.97,2.53,.97,-.011,.15,CURB,4)
                terrace(g,6.68,2.25,.82,.15,.18,LAWN,4)
            hedgerow(g,rng,sx*16.33,sy*18.7,8.86,pi/2)
            hedgerow(g,rng,sx*13.46,sy*25.18,5.47)
            for j in range(4):
                shrub(g,rng,15.37*sx,sy*(15.51+j*2.12),rng.uniform(.81,1.13),'camphor')
            for j in range(3):
                shrub(g,rng,sx*(11.14+1.89*j),24.42*sy,rng.uniform(.76,1.19),'laurel')
            for _ in range(40):
                x,y = sx*rng.uniform(10.8,15.57),sy*rng.uniform(25.44,25.72)
                blob(g,rng,(x,y,rng.uniform(.56,.9)),(.104,.103,.115),
                     rng.choice(['ef6347','ffe55f','f7eddd']),.13,4)
        for sy in (-1,1):
            for i in range(4):
                shrub(g,rng,sx*12.99,sy*(9.35+1.31*i),.72,'laurel')
        for i in range(8):
            shrub(g,rng,sx*13.31,-3.69+1.05*i,.62,'camphor')
    for x,y,h,kind in [
        (-15.56,17,6.62,'laurel'),(-15.61,-20,7.13,'camphor'),
        (15.63,-17.61,5.06,'lime'),(15.52,20.75,6.25,'camphor'),
        (-12.41,-24.61,5.22,'lime'),(12.25,-24.59,3.72,'laurel')]:
        tree(g,rng,x,y,h,kind)


def grove(g,rng):
    # Open sightline along the west porch; reserve the tallest trees for the far edge.
    for sign in (-1,1):
        for i in range(10):
            y = -30+i*6.47
            x = sign*rng.uniform(28.87,30.43)
            h = rng.uniform(9.1,14.7) if sign<0 else rng.uniform(6.2,9.92)
            kind = rng.choice(['laurel','lime','camphor','cedar'])
            if i in (0,3,7):
                kind = {0:'ginkgo',3:'copper',7:'ginkgo'}[i]
                h *= 1.16
            tree(g,rng,x,y,h,kind)
            if sign<0 or i in [0,4,8]:
                tree(g,rng,sign*31.03,y+2.5,rng.uniform(5.84,8.36),rng.choice(['lime','camphor']))
        for i in range(65):
            shrub(g,rng,sign*rng.uniform(27.4,31.6),rng.uniform(-30,29),rng.uniform(.53,1.44),
                  rng.choice(['laurel','lime','camphor']))
        for i in range(7):
            x = (6+i*3.26)*sign
            y = 40.45-max(abs(x)-18,0)*.73
            tree(g,rng,x,y,rng.uniform(7.6,13.48),rng.choice(['laurel','camphor','cedar','camphor','ginkgo']))
        for i in range(5):
            x = (6+i*4.94)*sign
            h = rng.uniform(4,6) if sign>0 else rng.uniform(6.04,9.41)
            tree(g,rng,x,-42.09+max(abs(x)-18,0)*.73,h,
                 rng.choice(['camphor','lime','laurel','maple']))
        for sy in (-1,1):
            for i in range(24):
                x = rng.uniform(4.86,26)
                y = rng.uniform(40.46,43.23)-max(x-18,0)*.69
                shrub(g,rng,sign*x,sy*y-1,rng.uniform(.65,1.37),rng.choice(['camphor','laurel']))
    for sx in (-1,1):
        for sy in (-1,1):
            x,y = 26.1*sx,sy*35.91-1.17
            tree(g,rng,x,y,7.53 if sx>0 else 10.1,'laurel' if sy<0 else 'lime')
            tree(g,rng,x*.87,y+sy*1.78,6.4,'copper' if sx==sy else 'camphor')
            for _ in range(15):
                shrub(g,rng,x+rng.uniform(-2.16,1.32),y+rng.uniform(-2.1,1.49),rng.uniform(.44,1.34))
    g.part('Grass and fallen leaves','Foliage')
    for _ in range(425):
        x = rng.choice([-1,1])*rng.uniform(27.03,32.47)
        y = rng.uniform(-30.9,29.9)
        tuft(g,rng,x,y,-.065,rng.uniform(.16,.51),rng.choice(['c8cf5b','74912e','a7bf48']))
    for _ in range(1050):
        x,y = rng.uniform(-28,28),rng.uniform(-40,39)
        if abs(x)<14 and abs(y)<27:
            continue
        w = rng.uniform(.038,.124)
        g.face([(x-w,y,.03),(x,y-w*.52,.029),(x+w,y+w*.5,.034),(x,y+w*.71,.04)],
               rng.choice(['dc8526','eec144','bdb749','ec9f36','919937']))


def backdrop(g):
    """Off-stage woods for the wide illustration only."""
    g.select('Backdrop','Ground')
    g.block(0,0,-3.11,276,320,2.96,'739537')
    g.block(0,-86,-.15,6.99,81,.04,'bd8861')
    g.block(0,81,-.15,6.99,74,.04,'bd8861')
    rng = Random(976)
    for i in range(-15,16):
        for j in range(-16,17):
            x = 6.7*i+rng.uniform(-2.71,2.71)
            y = 6.74*j+rng.uniform(-2.68,2.68)
            if abs(x)<34 and abs(y)<46 or abs(x)<5.64:
                continue
            # Cull areas far outside the projection of the plate.
            if abs(x*.83+y*.56)>83 or abs(-.26*x+.39*y)>62:
                continue
            kind = rng.choices(list(GROVES),[30,25,19,5,6,6,9])[0]
            height = rng.uniform(8.4,15.5)
            if x*.56-y*.83 > 28:
                height *= .56
            tree(g,rng,x,y,height,kind,detail=True)


def garden(g):
    rng = Random(1953)
    g.select('Garden','Ground')
    plaza(g,rng)
    beds(g,rng)
    grove(g,rng)
    street(g,rng)
