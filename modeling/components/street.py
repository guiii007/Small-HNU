"""Original campus miniatures. Local facing direction is -Y."""
from math import cos, sin, pi
from .plants import blob
from .paint import GOLD, IVORY, RED, WOOD, JADE, CARVE
from .mesh import tint

IRON = '25454a'
PINE = 'bc6b35'
TIRE = '30303a'


def bench(g,x,y,angle=0):
    g.part('Benches','Wood')
    with g.frame((x,y,.016),angle):
        for side in (-1,1):
            for t in (-.19,.19):
                g.block(.82*side,t,0,.119,.116,.434,IRON)
            g.block(.82*side,0,.34,.13,.61,.095,IRON)
            g.beam((.82*side,.19,.1),(.82*side,.35,.94),.08,IRON)
        for i in range(4):
            g.block(0,(i-1.5)*.147,.439,2.27,.128,.072,PINE)
        for i in range(3):
            g.block(0,.23+.03*i,.565+.145*i,2.27,.07,.122,PINE)


def lamp(g,rng,x,y):
    g.part('Globe lamps','Enamel')
    for z,r,h,tone in [(.0,.31,.16,CARVE),(.16,.208,.53,IRON),(.69,.16,.09,GOLD),
                       (.78,.087,2.61,IRON),(3.39,.147,.09,GOLD),(3.48,.219,.156,IRON)]:
        g.column(x,y,z,r,h,tone,sides=8)
    blob(g,rng,(x,y,3.918),(.335,.335,.35),'fff6c8',0,9)
    g.column(x,y,4.208,.17,.17,IRON,.024,8)


def bicycle(g,x,y,angle,paint):
    g.part('Bikes','Enamel')
    with g.frame((x,y,.032),angle):
        for cx in (-.576,.576):
            loop = [(cx+.34*cos(i*pi/8),0,.34+.34*sin(i*pi/8)) for i in range(17)]
            g.path(loop,.049,TIRE)
            for i in range(4):
                g.beam(loop[i],loop[i+8],.012,'c6bfaa')
        rear = (-.576,0,.34)
        hub = (-.09,0,.345)
        seat = (-.252,0,.764)
        head = (.405,0,.772)
        g.path([rear,hub,head,seat,rear],.045,paint)
        g.beam(seat,hub,.04,paint)
        g.beam((.576,0,.34),(.36,0,1.04),.044,IRON)
        g.beam((.36,-.26,1.04),(.36,.26,1.04),.042,TIRE)
        g.block(-.24,0,.755,.269,.19,.068,TIRE)
        g.block(.57,0,.758,.286,.34,.198,IRON)
        g.block(.57,0,.907,.3,.366,.063,'795932')
        g.beam(hub,(-.12,-.19,0),.029,IRON)


def walker(g,rng,x,y,angle,shirt,trousers,bag='c67332',step=1):
    g.part('Passing students','Cloth')
    with g.frame((x,y,.024),angle):
        skin = rng.choice(['efb383','efbe93','ce8f69'])
        for sign in (-1,1):
            dx = sign*.107
            foot = step*.236*sign
            knee = (dx,.54*foot-.072,.458)
            g.rod((dx,0,.908),knee,.104,trousers,.075,7)
            g.rod(knee,(dx,foot,.114),.079,trousers,.069,6)
            g.block(dx,foot-.034,.006,.165,.256,.1,'fff8de')
            g.block(dx,foot,.1,.143,.15,.046,'fdf2d3')
            elbow = (sign*.272,-foot*.62,1.079)
            g.rod((sign*.192,0,1.372),elbow,.084,shirt,.072,6)
            g.rod(elbow,(sign*.261,-foot*.93-.047,.899),.065,skin,.051,6)
        g.rod((0,0,.82),(0,-.03,1.42),.224,shirt,.218,8)
        g.column(0,-.03,1.4,.095,.14,skin,sides=7)
        blob(g,rng,(0,-.059,1.603),(.188,.186,.226),skin,.018,8)
        blob(g,rng,(0,-.023,1.709),(.211,.208,.174),'382425',.033,8)
        if rng.random()<.43:
            blob(g,rng,(0,.136,1.592),(.16,.12,.189),'382425',.04,6)
        if bag:
            g.block(0,.203,1.006,.329,.154,.392,bag)
            g.block(0,.28,1.02,.295,.056,.189,tint(bag,.77))
            for sign in (-1,1):
                g.beam((sign*.137,-.165,1.115),(sign*.15,-.172,1.403),.044,bag)
                g.beam((sign*.15,-.172,1.403),(sign*.131,.173,1.403),.044,bag)


def cat(g,rng,x,y,angle):
    g.part('Courtyard cats','Cloth')
    with g.frame((x,y,.012),angle):
        blob(g,rng,(0,0,.231),(.153,.22,.236),'ef8b32',.035)
        blob(g,rng,(0,-.131,.442),(.17,.16,.158),'ff9e36',.035)
        for side in [-1,1]:
            g.column(side*.1,-.12,.515,.09,.134,'ea7925',.009,4)
            g.column(side*.066,-.149,0,.043,.215,IVORY,sides=6)
            g.block(side*.073,-.273,.46,.03,.024,.032,WOOD)
        g.path([(0,.133,.092),(.21,.28,.078),(.279,.014,.05),(.21,-.082,.09)],.075,'ef8b32')


def street(g,rng):
    for sign in (-1,1):
        for y in (-28.4,-11.9,11.9,28.4):
            lamp(g,rng,19.72*sign,y)
        lamp(g,rng,sign*10.21,-28.04)
        for y in (-19.7,18.4):
            bench(g,17.57*sign,y,sign*pi/2)
        bench(g,sign*14.41,-26.55)
    for i,c in enumerate(['207771','ecae25','d7422f','3b6480']):
        bicycle(g,-13.46+i*1.06,-27.78,1.03+.12*i,c)
    for i in range(3):
        bicycle(g,18.27,14.03+i*.8,-.49,'dd9d34' if i==0 else JADE)
    for group in [
        (-3,-31,.9,'f4e8bb','2d4563','af4734',1),(-2.4,-31.65,1.18,'296f9e','1e3945','fbba34',-.87),
        (4.2,-29.9,3.25,'b93328','ebd395',None,.52),(5,-30.3,3.1,'fff2cd','263a52','29404e',-.87),
        (15.2,-12.73,2.79,'e9ac2d','384041','ecf6c9',1),(15.1,-6.1,1.16,'fff5d6','427697','a6472a',.87),
        (19,4.5,.29,'298776','32415b',None,.95),(19.79,4.77,.31,'feead3','87392c','c86037',-.96),
        (-20,9,1.6,'f0c25b','6d452f',None,.37),(-17.76,-4.38,2.85,'e15735','3c5d6e','594858',-.79),
        (11.7,30,.23,'96b9d3','692f28',None,.86),(13,31,.32,'a1718f','3a435e','b67d3f',1),
        (-12,-37.6,1.63,'ee9962','513449',None,.95),(-12.7,-38.3,1.41,'f9eee1','485256','4e6481',-.8)]:
        walker(g,rng,*group)
    cat(g,rng,8.1,-29.81,.2)
    cat(g,rng,17.62,17.01,-.38)
