"""Stylised, deterministic canopy silhouettes; no textures or external assets."""
from math import cos, pi, sin
from random import Random
from mathutils import Vector
from .mesh import mix, tint

# Shade, midtone, sunlit leaf.
GROVES = {
    'laurel': ('235242','528448','9cbb53'),
    'camphor': ('164a40','39794e','7faa58'),
    'lime': ('426b3b','739c38','b9d052'),
    'maple': ('892f25','e9691b','ffaf35'),
    'copper': ('8d4c24','d67f26','ffd34b'),
    'ginkgo': ('8e6428','e9ad23','ffed58'),
    'cedar': ('12463b','246755','65a560'),
}
BARK = '644331'


def blob(g, rng, center, size, tone, rough=.12, n=6):
    """A faceted tuft with two staggered rings and a lighter top."""
    x,y,z = center
    a,b,h = size
    phase = rng.uniform(0,pi)
    points = [(x,y,z-h)]
    for k in (0,1):
        for i in range(n):
            t = (i+.42*k)*2*pi/n+phase
            r = (.93-.12*k)*rng.uniform(1-rough,1+rough)
            points.append((x+a*r*cos(t),y+b*r*sin(t),z+h*(-.31+.76*k+rng.uniform(-rough,rough))))
    points.append((x+a*rng.uniform(-.2,.2),y,z+h))
    faces, colors = [], []
    for i in range(n):
        j=(i+1)%n
        faces.extend([(0,1+j,1+i),(1+i,1+j,1+n+i),(1+n+i,1+j,1+n+j),
                      (1+n+i,1+n+j,2*n+1)])
        for light in (.74,.94,1.01,1.1):
            colors.append(tint(tone,light*rng.uniform(.93,1.05)))
    g.mesh(points,faces,colors)


def tuft(g, rng, x, y, z, r, tone, count=6):
    for _ in range(count):
        t = rng.random()*2*pi
        w = r*rng.uniform(.44,.91)
        u,v = cos(t)*w,sin(t)*w
        g.face([(x+.16*v,y-.16*u,z),(x-.16*v,y+.16*u,z),
                (x+u,y+v,z+rng.uniform(.35,1.2)*r)],tint(tone,rng.uniform(.86,1.18)))


def leaves(g, rng, origin, size, palette, light, details):
    shade,mid,top = palette
    tone = mix(shade,mid,light*1.9) if light<.52 else mix(mid,top,(light-.52)*1.76)
    blob(g,rng,origin,size,tone,.24)
    if not details:
        return
    a,b,h = size
    # A broken fringe catches sunlight along the outside of a crown.
    for i in range(9):
        t = i*2.39996
        r = rng.uniform(.48,1.05)
        x,y,z = origin+Vector((a*cos(t)*r,b*sin(t)*r,h*(1-r*.89+rng.uniform(-.51,.26))))
        length = rng.uniform(.09,.21)*a
        u,v = cos(t)*length,sin(t)*length
        g.face([(x-u,y-v,z-.55*length),(x-v,y+u,z+.1*length),(x+u,y+v,z+.56*length),
                (x+v,y-u,z)],mix(tone,top,rng.uniform(.15,.82)))


def tree(g, rng, x, y, h, kind='laurel', detail=True):
    """The trunk forks below the foliage. Golden crowns are taller and narrower."""
    palette = GROVES[kind]
    narrow = kind in ('ginkgo','cedar')
    width = h*(.245 if narrow else .394)
    g.part('Tree trunks','Wood')
    g.column(x,y,0,.038*h,.17*h,BARK,.022*h,7)
    g.column(x,y,.16*h,.022*h,.6*h,BARK,.007*h,7)
    if detail:
        for i in range(4):
            angle = i*pi*.5+.49
            g.rod((x,y,.083*h),(x+cos(angle)*.073*h,y+sin(angle)*.073*h,.06),
                  h*.025,BARK,.05,5)
    with g.frame((x,y,0)):
        phase = rng.uniform(0,pi)
        layers = [(6,.535,.69,.38),(5,.707,.54,.44),(3,.839,.28,.415),(1,.92,0,.37)]
        if narrow:
            layers = [(5,.45,.62,.48),(5,.611,.51,.44),(4,.737,.4,.43),(3,.85,.26,.37),(1,.943,0,.338)]
        for count, level, offset, rad in layers:
            for i in range(count):
                phase += 2.39996
                t = i*2*pi/count + level*19 + rng.uniform(-.21,.21)
                reach = width*offset*rng.uniform(.75,1.13)
                tip = Vector((reach*cos(t),reach*sin(t),h*(level+rng.uniform(-.072,.042))))
                if level<.78:
                    g.part('Tree trunks','Wood')
                    fork = Vector((tip.x*.44,tip.y*.44,tip.z-h*.13))
                    g.rod((0,0,(.29+level*.13)*h),fork,.014*h,BARK,h*.008,5)
                    g.rod(fork,tip,.008*h,BARK,h*.003,5)
                g.part('Canopy · '+kind,'Foliage')
                r = rad*width*rng.uniform(.75,1.19)
                light = max(.12,min(1,(level-.2)*1.02+rng.uniform(-.13,.16)))
                leaves(g,rng,tip,(r,r*1.02,r*(1.34 if narrow else .93)),palette,light,detail)
                if detail:
                    shift = Vector((.82*r*cos(phase),.82*r*sin(phase),r*rng.uniform(-.68,.18)))
                    leaves(g,rng,tip+shift,(r*.53,r*.63,r*.53),palette,light*.91,True)
        if detail:
            for _ in range(9):
                a = rng.uniform(0,2*pi)
                tuft(g,rng,.45*cos(a),.45*sin(a),.11,rng.uniform(.14,.41),'81a549')


def shrub(g, rng, x, y, r, green='laurel', z=.13):
    g.part('Garden shrubs','Foliage')
    _,mid,light = GROVES[green]
    blob(g,rng,(x,y,z+.39*r),(r,r*.88,r*.86),mid)
    for i in range(4):
        t = i*1.57+.23
        center = (x+cos(t)*r*.61,y+sin(t)*r*.61,z+r*rng.uniform(.38,.7))
        blob(g,rng,center,(r*.51,r*.56,r*.53),mix(mid,light,rng.random()*.75),.23,5)


def hedgerow(g,rng,x,y,length,angle=0):
    g.part('Clipped hedges','Foliage')
    with g.frame((x,y,.1),angle):
        g.block(0,0,.03,length,.82,.58,'4a7837')
        n=round(length/.59)
        for j in range(n):
            tone = tint('80a944',rng.uniform(.77,1.09))
            blob(g,rng,((j+.5-n/2)*length/n,0,.55),(.5,.56,rng.uniform(.35,.48)),tone,.15,5)
