import math,random,html,subprocess,json,pathlib
F='/home/claude/little-hive-house/tools/fonts/'
FONTS={'play':'PlayfairDisplay-Italic[wght].ttf','jos':'JosefinSans[wght].ttf','cav':'Caveat-SemiBold.ttf','cor':'CormorantGaramond-SemiBoldItalic.ttf','cin':'Cinzel[wght].ttf','dm':'DMSerifDisplay-Regular.ttf','gur':'noto-serif-gurmukhi-700.ttf'}
CSS=''.join(f"@font-face{{font-family:{k};src:url('file://{F}{v}');font-weight:100 900}}" for k,v in FONTS.items())
W,H=600,2100   # 2 x 7 pol. (era 2 x 6 até 29 dez 2026)
def T(x,y,s,f,size,fill,w=600,ls=0,a='middle',extra=''):
    return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}" letter-spacing="{ls}" {extra}>{html.escape(s)}</text>'
def R(x,y,w,h,f,rx=0,e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" rx="{rx}" {e}/>'
def C(x,y,r,f,e=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def P(d,f='none',e=''): return f'<path d="{d}" fill="{f}" {e}/>'
def st(c,w): return f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
def G(i,stops): return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)+'</linearGradient>'
def frame(c,w=4,m=46,rx=0): return R(m,m,W-2*m,H-2*m,'none',rx,st(c,w))
def hexa(cx,cy,r): return 'M'+' L'.join(f'{cx+r*math.cos(math.radians(60*i-30)):.1f} {cy+r*math.sin(math.radians(60*i-30)):.1f}' for i in range(6))+'Z'

def books(y,cols,base=300,w=400,seed=1):
    r=random.Random(seed); o=''; 
    for i,c in enumerate(cols):
        h=[58,46,64,50,56,48][i%6]; ww=w-r.randint(0,70); x=base-ww/2+r.randint(-16,16); y-=h
        o+=R(x,y,ww,h,c,7)+R(x+26,y,9,h,'#fff',0,'opacity=".45"')+R(x+ww-44,y,9,h,'#fff',0,'opacity=".45"')+R(x+ww*0.3,y+h/2-3,ww*.36,6,'#fff',3,'opacity=".5"')
    return o,y
def cat(x,y,s,c,eye='#fff'):   # gato sentado de costas para a frente, base em (x,y)
    return f'<g transform="translate({x},{y}) scale({s})">'+P('M58 -8 C120 -6 138 -52 112 -84 C104 -95 90 -86 97 -76 C112 -52 96 -30 56 -34Z',c)+P('M-62 0 C-80 -70 -56 -128 -34 -150 C-58 -170 -60 -204 -52 -246 L-22 -222 C-8 -227 8 -227 22 -222 L52 -246 C60 -204 58 -170 34 -150 C56 -128 80 -70 62 0Z',c)+'</g>'
def dog(x,y,s,c):
    return f'<g transform="translate({x},{y}) scale({s})">'+P('M54 -20 C96 -30 112 -66 104 -92 C100 -102 90 -98 90 -88 C90 -66 76 -52 50 -52Z',c)+P('M-64 0 C-78 -62 -58 -118 -36 -142 C-46 -152 -50 -164 -50 -176 C-74 -160 -88 -178 -82 -206 C-77 -232 -56 -246 -36 -238 C-14 -248 14 -248 36 -238 C56 -246 77 -232 82 -206 C88 -178 74 -160 50 -176 C50 -164 46 -152 36 -142 C58 -118 78 -62 64 0Z',c)+'</g>'
def flower(x,y,r,c,ce,n=8,rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot})">'+''.join(f'<ellipse cx="0" cy="{-r*.62}" rx="{r*.27}" ry="{r*.5}" fill="{c}" transform="rotate({360/n*i})"/>' for i in range(n))+C(0,0,r*.27,ce)+'</g>'
def leaf(x,y,l,rot,c): return f'<g transform="translate({x},{y}) rotate({rot})">'+P(f'M0 0 C{l*.35} {-l*.3} {l*.32} {-l*.75} 0 {-l} C{-l*.32} {-l*.75} {-l*.35} {-l*.3} 0 0Z',c)+P(f'M0 0 L0 {-l*.8}','none',st('#ffffff',2)+' opacity=".35"')+'</g>'

D={}
# 1 noite
def noite(bicho='cat'):
    r=random.Random(4); o=f'<defs>{G("n",[(0,"#1d2945"),(.62,"#3c4a6e"),(1,"#8d7f92")])}</defs>'+R(0,0,W,H,'url(#n)')
    for _ in range(70):
        x,y=r.randint(30,570),r.randint(60,1420)
        if 90<x<510 and 800<y<1160: continue
        o+=C(x,y,r.choice([1.6,2.2,3]),'#fdf0cf',f'opacity="{r.uniform(.4,1):.2f}"')
    o+=C(300,550,150,'#f7e3b0')+C(300,550,190,'#f7e3b0','opacity=".10"')+C(300,550,240,'#f7e3b0','opacity=".06"')+C(250,510,22,'#ecd292')+C(345,600,30,'#ecd292')+C(330,485,13,'#ecd292')
    b,y=books(H,['#a9604a','#e0b46a','#6f8a82','#d9cdb8','#8c4f55'],300,440,3)
    o+=frame('#f7e3b0',3)+b+(cat if bicho=='cat' else dog)(300,y+3,1.05 if bicho=='cat' else 1.12,'#1a2238')
    o+=T(300,910,'just one','play',92,'#fdf3dc')+T(300,1010,'more','play',92,'#fdf3dc')+T(300,1110,'chapter','play',92,'#fdf3dc')
    return o
D['one-more-chapter']=noite
D['one-more-chapter-dog']=lambda: noite('dog')   # a mesma noite com um cachorrinho (Thiago, 30/dez/2026)
# 2 abelha
def abelha():
    o=R(0,0,W,H,'#fbeed2'); r=random.Random(8)
    s=66
    for row in range(-1,26):
        for c in range(-1,7):
            cx=c*s*math.sqrt(3)+(row%2)*s*math.sqrt(3)/2; cy=row*s*1.5
            d=abs(cy-1030)
            if d<330: continue
            k=r.random(); f=['#f2a81d','#f6bf55','#f9d88a','#e8952a','#fbe6b4'][int(k*5)]
            op=min(1,(d-300)/260)
            o+=P(hexa(cx,cy,s-5),f,f'opacity="{op:.2f}"')
    o+=f'<g transform="translate(300,840) rotate(-14)">'+''.join(f'<ellipse cx="{sx*46}" cy="-52" rx="30" ry="58" fill="#fff" opacity=".92" transform="rotate({sx*28} {sx*46} -52)" {st("#cdb98f",3)}/>' for sx in(-1,1))+'<ellipse rx="66" ry="46" fill="#f2a81d"/><clipPath id="bb"><ellipse rx="66" ry="46"/></clipPath><g clip-path="url(#bb)">'+R(-34,-60,19,120,'#2b2118')+R(2,-60,19,120,'#2b2118')+R(38,-60,40,120,'#2b2118')+'</g>'+C(-58,-6,27,'#2b2118')+P('M-70 -28 C-82 -48 -94 -48 -98 -42','none',st('#2b2118',5))+P('M-58 -32 C-62 -54 -76 -62 -84 -58','none',st('#2b2118',5))+'</g>'
    o+='<g transform="translate(0,150)">'+P('M350 735 C430 800 470 700 400 690 C340 684 350 770 440 790','none',st('#a98a55',4)+' stroke-dasharray="3 14"')
    o+=T(300,900,'bee still','dm',104,'#2b2118')+T(300,975,'AND READ A WHILE','jos',34,'#8a5a12',600,6)+'</g>'
    return o
D['bee-still']=abelha
# 3 saudade
def saudade():
    o=R(0,0,W,H,'#f6efdf')
    cores=['#2f6b4f','#e4b23f','#2f568f','#e4b23f']
    # borda de carta aérea
    o+='<clipPath id="bd"><path clip-rule="evenodd" d="M0 0H600V2100H0Z M52 52V2048H548V52Z"/></clipPath><g clip-path="url(#bd)">'
    for i in range(-14,54): o+=P(f'M{-60} {i*52} L660 {i*52-560} L660 {i*52-560+30} L-60 {i*52+30}Z',cores[i%4])
    o+='</g>'+R(52,52,496,1996,'none',0,st('#cdbf9f',3))
    o+=f'<g transform="translate(396,120)">'+R(0,0,116,142,'#fff',0,'')+R(9,9,98,124,'#cfe3e4')+C(58,56,30,'#e4b23f')+P('M9 104 C36 74 52 108 70 88 C84 76 98 92 107 86 V133 H9Z','#2f6b4f')+R(0,0,116,142,'none',0,st('#cdbf9f',5)+' stroke-dasharray="1 11"')+'</g>'
    for i in range(4): o+=P(f'M250 {170+i*20} q22 -16 44 0 t44 0 t44 0','none',st('#7a8794',4)+' opacity=".8"')
    o+=C(228,200,52,'none',st('#7a8794',4)+' opacity=".8"')+T(228,212,'♥','jos',34,'#7a8794')
    o+=f'<g transform="translate(345,1070) rotate(-90)">'+T(0,0,'saudade','play',268,'#2f568f',600)+'</g>'
    o+=T(300,1880,'a falta que','cav',72,'#a2452f')+T(300,1948,'você me faz','cav',72,'#a2452f')
    return o
D['saudade']=saudade
# 4 waheguru
def sikh():
    o=R(0,0,W,H,'#1c2c55')
    o+=frame('#d9ae55',5,44)+frame('#d9ae55',2,58)
    for y in range(100,2030,54):
        for x in (82,518): o+=f'<g transform="translate({x},{y}) rotate(45)">'+R(-7,-7,14,14,'#d9ae55')+'</g>'
    o+='<g transform="translate(0,80)">'+P('M130 1180 V560 C130 380 240 330 300 250 C360 330 470 380 470 560 V1180Z','#f7eccf')+P('M150 1160 V566 C150 400 248 350 300 284 C352 350 450 400 450 566 V1160Z','none',st('#d9ae55',4))
    for i in range(24):
        a=math.radians(i*15); o+=P(f'M{300+118*math.cos(a):.1f} {600+118*math.sin(a):.1f} L{300+(146 if i%2 else 138)*math.cos(a):.1f} {600+(146 if i%2 else 138)*math.sin(a):.1f}','none',st('#d9ae55',5))
    o+=C(300,600,104,'#1c2c55')+T(300,646,'ੴ','gur',116,'#e9c677')
    o+=T(300,890,'ਵਾਹਿਗੁਰੂ','gur',86,'#1c2c55')+T(300,1000,'Waheguru','play',60,'#a9752a')
    o+=T(300,1056,'THE WONDROUS','jos',22,'#1c2c55',600,4)+T(300,1090,'LORD','jos',22,'#1c2c55',600,4)+'</g>'
    o+=T(300,1520,'Chardi Kala','play',66,'#e9c677')+T(300,1574,'ALWAYS IN HIGH SPIRITS','jos',23,'#f7eccf',500,2)
    # sol nascente
    for i in range(-5,6):
        a=math.radians(-90+i*16); o+=P(f'M{300+128*math.cos(a):.1f} {1950+128*math.sin(a):.1f} L{300+176*math.cos(a):.1f} {1950+176*math.sin(a):.1f}','none',st('#e39a3b',10))
    return o+P('M194 1950 A106 106 0 0 1 406 1950Z','#e39a3b')+P('M150 1950 H450','none',st('#d9ae55',6))
D['waheguru']=sikh
# 5 japão
def japao():
    o=f'<defs>{G("j",[(0,"#f3dcc6"),(.5,"#f8ebdb"),(1,"#f8ebdb")])}</defs>'+R(0,0,W,H,'url(#j)')
    o+='<g transform="translate(0,100)">'+C(390,430,128,'#c8503f')
    o+=P('M-40 930 C120 860 210 640 268 560 L340 560 C400 650 490 850 650 930Z','#4d6680')+P('M268 560 L340 560 C356 584 372 612 388 642 L356 622 L336 668 L306 618 L276 672 L250 624 L220 640 C238 610 254 582 268 560Z','#fbf6ee')
    for y,x,w in((300,40,210),(350,120,190),(800,330,240)): o+=R(x,y,w,16,'#fffaf2',8,'opacity=".85"')
    o+='</g>'
    cols=['#2f4b6e','#4a6d8c','#2f4b6e','#3b5d7d']
    for row in range(23):
        y=980+row*58
        for c in range(-1,7):
            x=c*116+(row%2)*58
            b=['#2f4b6e','#365577'][row%2]
            o+=C(x,y+58,58,b)+C(x,y+58,50,'none',st('#e9dcc6',4))+C(x,y+58,33,'none',st('#e9dcc6',4))+C(x,y+58,16,'none',st('#e9dcc6',4))
    # ramo de cerejeira
    o+=P('M-10 90 C90 110 150 150 250 130 M120 128 C150 180 190 210 240 220','none',st('#5b4038',12))
    for x,y,r in((250,126,46),(180,146,38),(242,222,42),(80,104,40),(150,196,30),(312,96,30)): o+=flower(x,y,r,'#eba9ad','#c8503f',5,x)
    o+=R(120,1390,360,330,'#f8ebdb',0,st('#c8503f',4))
    o+=T(300,1500,'slowly,','play',84,'#2f4b6e')+T(300,1582,'page by','play',72,'#2f4b6e')+T(300,1660,'page','play',72,'#2f4b6e')
    return o
D['page-by-page']=japao
# 6 flores
def flores():
    o=R(0,0,W,H,'#eef0e4')+frame('#6f8468',3,46); g='#6f8468'; g2='#8fa286'; Y=lambda y:2100-(1800-y)*1.19; import re as _r
    stems=[('M300 1800 C290 1400 330 1100 290 640',0),('M300 1800 C250 1500 190 1300 176 960',0),('M300 1800 C350 1520 420 1320 432 860',0),('M300 1800 C330 1600 470 1500 476 1240',0),('M300 1800 C270 1640 130 1560 120 1300',0)]
    for d,_ in stems: o+=P(_r.sub(r'(\d+) (\d+)',lambda m:f'{m[1]} {Y(int(m[2])):.0f}',d),'none',st(g,9))
    for x,y,l,a,c in((306,1000,120,50,g),(302,1130,130,-48,g2),(300,1290,130,46,g2),(214,1210,110,-60,g),(236,1390,110,40,g2),(405,1130,110,62,g),(372,1350,120,-34,g),(430,1010,90,-50,g2),(180,1090,80,48,g2),(440,1440,90,60,g2),(170,1480,90,-58,g),(300,820,100,-46,g)): o+=leaf(x,round(Y(y)),round(l*1.12),a,c)
    o+=flower(290,round(Y(600)),159,'#d98c74','#7a4a2c',12)+flower(182,round(Y(930)),110,'#f3d9a4','#c58a35',10,10)+flower(424,round(Y(830)),114,'#a9b9d0','#e4bb62',9,5)+flower(466,round(Y(1215)),81,'#e8b7a6','#a8604a',8)+flower(132,round(Y(1275)),81,'#fdf8ea','#e4bb62',12)
    o+=T(300,240,'bloom at','play',92,'#46573f')+T(300,338,'your own','play',92,'#46573f')+T(300,420,'PACE','jos',56,'#b1674f',600,16)
    return o
D['bloom']=flores
# 7 vitral
def vitral():
    o=R(0,0,W,H,'#3a3140'); r=random.Random(11)
    o+='<clipPath id="vt"><path d="M60 2040 V420 C60 210 210 110 300 60 C390 110 540 210 540 420 V2040Z"/></clipPath><g clip-path="url(#vt)">'
    pal=['#6d8fa8','#8fb0bd','#b9cfd0','#e8cf94','#e0ab62','#c97f5e','#9c5f6a','#7d9c86']
    cx,cy=300,640; rings=[0,120,215,320,440,580,740,920,1120,1330,1570]
    for i in range(len(rings)-1):
        n=16 if i<4 else 28; off=(i%2)*math.pi/n
        for k in range(n):
            a0=2*math.pi*k/n+off; a1=a0+2*math.pi/n; r0,r1=rings[i],rings[i+1]
            pt=lambda rr,a:f'{cx+rr*math.cos(a):.1f} {cy+rr*math.sin(a):.1f}'
            c=(['#f7e6b5','#efc978','#e0ab62'][min(i,2)] if i<3 else pal[(k*3+i*2+r.randint(0,1))%8])
            o+=P(f'M{pt(r0,a0)} L{pt(r1,a0)} L{pt(r1,a1)} L{pt(r0,a1)}Z',c,st('#3a3140',9))
    o+='</g>'
    o+=P('M300 510 V780 M218 600 H382','none',st('#3a3140',30))+P('M300 510 V780 M218 600 H382','none',st('#fffaf0',16))
    o+=R(96,1210,408,330,'#fbf4e4',0,st('#3a3140',10))+T(300,1320,'Be still','play',96,'#4a3a4c')+T(300,1400,'and know','cor',60,'#4a3a4c')+T(300,1460,'that I am God','cor',56,'#4a3a4c')+T(300,1514,'PSALM 46:10','jos',25,'#9c5f6a',600,5)
    return o+P('M60 2040 V420 C60 210 210 110 300 60 C390 110 540 210 540 420 V2040Z','none',st('#3a3140',16))
D['be-still']=vitral
# 8 bosque
def bosque():
    o=f'<defs>{G("b",[(0,"#e9e2cf"),(.55,"#cfd6c4"),(1,"#9fb09d")])}</defs>'+R(0,0,W,H,'url(#b)'); r=random.Random(21)
    o+=C(300,610,125,'#f8eccb')
    def tree(x,y,h,c):
        w=h*.36; s=P(f'M{x} {y} V{y-h*.2}','none',st('#5a4a3c',max(4,h*.03)))
        for i in range(5):
            t=y-h*.12-h*.17*i; ww=w*(1-i*.17); s+=P(f'M{x-ww/2:.0f} {t:.0f} Q{x} {t-h*.05:.0f} {x+ww/2:.0f} {t:.0f} L{x} {t-h*.32:.0f}Z',c)
        return s
    for c,y0,hh,n in(('#b7c3b2',1040,470,7),('#8ea38f',1290,540,6),('#647f6c',1620,640,5),('#3f5a4b',2110,760,4)):
        o+=P(f'M0 {y0-40} C150 {y0-90} 420 {y0+10} 600 {y0-60} V2100 H0Z',c)
        for i in range(n): o+=tree(int((i+.5)*600/n+r.randint(-26,26)),y0-30+r.randint(-15,20),int(hh*r.uniform(.7,1.05)),c)
    o+=T(300,240,'lost','play',120,'#3f5a4b')+T(300,318,'in a good','cor',64,'#3f5a4b')+T(300,438,'book','play',120,'#3f5a4b')
    return o
D['lost-in-a-book']=bosque
# personalizados
def pet(nome,bicho,fundo,cor,acc,sub):
    o=R(0,0,W,H,fundo)+frame(cor,3,46)
    for y in range(0,2200,120):
        for x in range(0,700,120):
            if 400<y<860 or y<70: continue
            o+=f'<g transform="translate({x+(y//120%2)*60},{y}) rotate(20) scale(.55)" fill="{acc}" opacity=".28"><ellipse cx="0" cy="12" rx="24" ry="19"/><circle cx="-28" cy="-14" r="10"/><circle cx="-10" cy="-28" r="10"/><circle cx="12" cy="-28" r="10"/><circle cx="29" cy="-13" r="10"/></g>'
    b,y=books(H,[cor,acc,'#d9cdb8',cor],300,430,5)
    o+=C(300,1490,225,'#fffaf0')+b+(cat if bicho=='cat' else dog)(300,y+3,1.85,cor)
    size=min(180,int(860/max(4,len(nome))))
    o+=C(300,330,0,'none')+T(300,620,nome,'play',size,cor,700)+T(300,695,sub,'jos',29,cor,600,4)
    o+=R(200,740,200,3,acc)
    return o
P_={'pet-luna':('Luna','cat','#f7e4d8','#5b3f4b','#d98c74','IS SAVING YOUR PAGE'),'pet-max':('Max','dog','#e3ebe6','#2f4f4f','#7fa694','IS SAVING YOUR PAGE'),'pet-marshall':('Marshall','cat','#f8edcf','#6b4a1e','#e0a93f','IS SAVING YOUR PAGE'),'pet-bella':('Bella','dog','#e4e6f1','#36406a','#94a0cc','IS SAVING YOUR PAGE')}
for k,a in P_.items(): D[k]=(lambda a=a: pet(*a))
def svg(k): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" height="100%" style="display:block">'+D[k]().replace('id="','id="'+k+'_').replace('url(#','url(#'+k+'_')+'</svg>'
def shot(htmls,out,w,h,scale=1):
    p=pathlib.Path(f'/tmp/arte-{__import__("os").getpid()}.html'); p.write_text(f'<meta charset=utf-8><style>{CSS}*{{margin:0;box-sizing:border-box}}</style>'+htmls)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--force-device-scale-factor={scale}',f'--window-size={w},{h}','--virtual-time-budget=4000',f'--screenshot={out}',f'file://{p}'],check=True,capture_output=True)

VERSO={'one-more-chapter':('#fdf3dc','#1d2945'),'one-more-chapter-dog':('#fdf3dc','#1d2945'),'bee-still':('#fdf5e0','#8a5a12'),'saudade':('#f6efdf','#2f568f'),'waheguru':('#f7eccf','#1c2c55'),'page-by-page':('#f8ebdb','#2f4b6e'),'bloom':('#eef0e4','#46573f'),'be-still':('#fbf4e4','#4a3a4c'),'lost-in-a-book':('#eceadb','#3f5a4b')}
def verso(k):
    bg,c=VERSO.get(k) or (P_[k][2],P_[k][3])
    o=R(0,0,W,H,bg)+T(300,240,'books','play',96,c)+T(300,330,'I loved','play',84,c)
    for i in range(14): o+=R(90,470+i*100,420,3,c,0,'opacity=".45"')
    return o+P(hexa(300,1925,30),'none',st(c,4))+T(300,2008,'LITTLE HIVE HOUSE','jos',23,c,600,5)
def svgv(k): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" height="100%" style="display:block">'+verso(k)+'</svg>'
def pdf(ks,out):
    # Letter em pé, 4 por folha deitados, 1/2 pol. entre eles; centralizado: o verso cai certo virando pela borda comprida
    pags=''
    for i in range(0,len(ks),4):
        g=ks[i:i+4]
        for lado in (0,1):
            b=''
            for n,k in enumerate(g):
                top=0.75+n*2.5
                b+=f'<div style="position:absolute;left:1.25in;top:{top}in;width:6in;height:2in;overflow:hidden"><div style="position:absolute;left:0;top:2in;width:2in;height:6in;transform-origin:0 0;transform:rotate(-90deg)">{svg(k) if lado==0 else svgv(k)}</div></div>'
                for x in (1.25,7.25):
                    for y in (top,top+2):
                        dx=-.22 if x<4 else .08; dy=-.22 if y==top else .08
                        b+=f'<i style="position:absolute;background:#777;left:{x+dx}in;top:{y}in;width:.14in;height:.6pt"></i><i style="position:absolute;background:#777;left:{x}in;top:{y+dy}in;width:.6pt;height:.14in"></i>'
            pags+=f'<section style="position:relative;width:8.5in;height:11in;overflow:hidden;page-break-after:always">{b}</section>'
    p=pathlib.Path('/tmp/folha.html'); p.write_text(f'<meta charset=utf-8><style>{CSS}@page{{size:8.5in 11in;margin:0}}*{{margin:0;box-sizing:border-box;-webkit-print-color-adjust:exact}}</style>'+pags)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--allow-file-access-from-files','--no-pdf-header-footer','--virtual-time-budget=5000',f'--print-to-pdf={out}',f'file://{p}'],check=True,capture_output=True)
if __name__=='__main__':
    ks=list(D)
    linha=lambda part,f:'<div style="display:flex;gap:26px;justify-content:center">'+''.join(f'<div style="width:290px;height:870px;flex:none;box-shadow:0 6px 18px #0004">{f(k)}</div>' for k in part)+'</div>'
    shot('<div style="padding:34px;background:#efe9de;display:grid;gap:34px">'+linha(ks[:6],svg)+linha(ks[6:],svg)+'</div>','/home/claude/papel/Marca-paginas - primeiros 12.png',1956,1842)
    pdf(ks,'/home/claude/papel/Marca-paginas - folhas para imprimir.pdf')
