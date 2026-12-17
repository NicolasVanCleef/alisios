import cairocffi as cairo, math, sys
def hexpts(cx, cy, r, sy=0.58):
    return [(cx + r*math.cos(math.radians(60*k)), cy + r*sy*math.sin(math.radians(60*k))) for k in range(6)]
def poly(c, pts, col):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgb(*col); c.fill()
def hx(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def cloud(c, x, y, s, col='#ffffff', sh='#d8e8f4'):
    for dx,dy,r,cc in [(-1.1,0.25,0.7,sh),(0,0.3,0.9,sh),(1.1,0.3,0.65,sh),(-1.1,0,0.7,col),(0,-0.25,1,col),(1.05,0.05,0.7,col),(0.4,0.35,0.7,col),(-0.5,0.35,0.7,col)]:
        c.arc(x+dx*s, y+dy*s, r*s, 0, 2*math.pi); c.set_source_rgb(*hx(cc)); c.fill()
def draw(size, maskable=False):
    S=1024; surf=cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size); c=cairo.Context(surf); c.scale(size/S, size/S)
    g=cairo.LinearGradient(0,0,0,S); g.add_color_stop_rgb(0,*hx('#3f9fd8')); g.add_color_stop_rgb(1,*hx('#a9dcf5')); c.rectangle(0,0,S,S); c.set_source(g); c.paint(); c.new_path()
    k = 0.78 if maskable else 1.0
    c.translate(S/2, S/2); c.scale(k,k); c.translate(-S/2,-S/2)
    cloud(c, 230, 300, 70); cloud(c, 820, 240, 55)
    cx, cy, r = 512, 470, 300
    top = hexpts(cx, cy, r); th = 46
    # roca de abajo (cono low-poly)
    tip=(cx+20, cy+360)
    rock=['#8a6a52','#a07a5c','#6e523f','#b38866','#7d5e48','#957055']
    for i in range(6):
        a=top[i]; b=top[(i+1)%6]
        if a[1]+b[1] > 2*cy - 20:
            poly(c,[(a[0],a[1]+th),(b[0],b[1]+th),tip],hx(rock[i]))
    mid=[(cx-150,cy+150),(cx+130,cy+170),(cx+20,cy+360)]
    poly(c,[(top[2][0],top[2][1]+th),mid[0],tip],hx('#6e523f')); poly(c,[(top[1][0],top[1][1]+th),mid[1],tip],hx('#a07a5c'))
    # canto de tierra y pasto
    for i,col in [(0,'#5aa63c'),(1,'#4c9433'),(2,'#62b043')]:
        a=top[i]; b=top[(i+1)%6]; poly(c,[a,b,(b[0],b[1]+th),(a[0],a[1]+th)],hx(col))
    for i,col in [(0,'#9b6a43'),(1,'#875a38'),(2,'#a8774c')]:
        a=top[i]; b=top[(i+1)%6]; poly(c,[(a[0],a[1]+th*0.45),(b[0],b[1]+th*0.45),(b[0],b[1]+th),(a[0],a[1]+th)],hx(col))
    poly(c, top, hx('#7cc955'))
    # sector amarillo (campo) y rosado
    poly(c,[(cx,cy),top[0],top[1]],hx('#f2c23a')); poly(c,[(cx,cy),top[3],top[4]],hx('#f3a8c6'))
    for t in [(cx,cy),top[0],top[1],top[3],top[4]]: pass
    c.set_line_width(5); c.set_source_rgba(1,1,1,0.55)
    for p in top: c.move_to(cx,cy); c.line_to(*p)
    c.stroke()
    # árboles rosados y verdes
    def tree(x,y,s,col):
        c.set_source_rgb(*hx('#7a5236')); c.rectangle(x-5*s,y-26*s,10*s,26*s); c.fill()
        c.arc(x,y-40*s,24*s,0,2*math.pi); c.set_source_rgb(*hx(col)); c.fill()
        c.arc(x-7*s,y-46*s,11*s,0,2*math.pi); c.set_source_rgba(1,1,1,0.35); c.fill()
    for x,y,s,col in [(300,430,1.1,'#2f8a3e'),(370,395,0.9,'#3c9b48'),(640,560,1.0,'#e77aa6'),(720,520,0.9,'#f08cb4'),(260,520,0.85,'#e77aa6')]: tree(x,y,s,col)
    # molino
    mx,my=540,450
    c.set_source_rgb(*hx('#eef3f8')); c.move_to(mx-42,my+30); c.line_to(mx+42,my+30); c.line_to(mx+26,my-120); c.line_to(mx-26,my-120); c.close_path(); c.fill()
    c.set_source_rgb(*hx('#cfd9e4')); c.move_to(mx+10,my+30); c.line_to(mx+42,my+30); c.line_to(mx+26,my-120); c.line_to(mx+6,my-120); c.close_path(); c.fill()
    c.set_source_rgb(*hx('#2f6fd6')); c.move_to(mx-40,my-115); c.line_to(mx+40,my-115); c.line_to(mx,my-175); c.close_path(); c.fill()
    c.set_source_rgb(*hx('#244fae')); c.move_to(mx,my-115); c.line_to(mx+40,my-115); c.line_to(mx,my-175); c.close_path(); c.fill()
    c.set_source_rgb(*hx('#3a2f4d')); c.rectangle(mx-12,my-10,24,40); c.fill()
    hub=(mx,my-112)
    for a in [20,110,200,290]:
        t=math.radians(a); ex=hub[0]+170*math.cos(t); ey=hub[1]+170*math.sin(t)
        nx,ny=-math.sin(t),math.cos(t)
        c.set_source_rgb(*hx('#ffffff')); c.move_to(hub[0]+40*math.cos(t)+0*nx,hub[1]+40*math.sin(t)); c.line_to(ex,ey); c.line_to(ex+34*nx,ey+34*ny); c.line_to(hub[0]+40*math.cos(t)+34*nx,hub[1]+40*math.sin(t)+34*ny); c.close_path(); c.fill()
        c.set_source_rgb(*hx('#c96d3b')); c.set_line_width(10); c.move_to(*hub); c.line_to(ex,ey); c.stroke()
    c.arc(*hub,16,0,2*math.pi); c.set_source_rgb(*hx('#3a2f4d')); c.fill()
    cloud(c, 210, 760, 85); cloud(c, 830, 700, 75)
    return surf
for name,size,m in [('icon-192.png',192,False),('icon-512.png',512,False),('apple-touch-icon.png',180,False),('icon-maskable-512.png',512,True)]:
    draw(size,m).write_to_png(sys.argv[1]+'/'+name)
