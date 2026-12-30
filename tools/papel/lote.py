import json,re,io,subprocess,pathlib,random
import arte as A
from PIL import Image,ImageOps,ImageDraw
import numpy as np
V={}
def var(k,base,trocas): V[k]=(base,trocas)
def out(k):
    if k in V:
        b,t=V[k]; s=A.D[b]()
        for a,c in t:
            assert a in s,(k,a); s=s.replace(a,c)
        return s
    return A.D[k]()
def tx(old,new): return ('>'+old+'<','>'+new+'<')
N=[('#1d2945','#1d2945')]
def noite(k,l,pal=None,tam=92):
    t=[tx(a,b) for a,b in zip(('just one','more','chapter'),l)]
    if tam!=92: t.append(('font-size="92"',f'font-size="{tam}"'))
    if pal: t+=list(zip(('#1d2945','#3c4a6e','#8d7f92','#1a2238'),pal))
    var(k,'one-more-chapter',t)
noite('dream-a-little',['dream','a little','longer'],('#23303f','#3f5d6b','#a7b6a6','#182530'))
noite('good-night-stories',['good','night','stories'],('#3a2743','#6a4a66','#d2a08f','#2a1a33'))
noite('one-page-at-a-time',['one page','at a','time'],('#173a3f','#2f6260','#b8b48b','#0f2a2e'))
noite('so-mais-um-capitulo',['só mais','um','capítulo'])
noite('un-capitulo-mas',['un','capítulo','más'],('#4a2530','#83454a','#e0a882','#331820'))
noite('stay-up-late',['stay up','read','late'],('#2b2b2f','#55525c','#a99a90','#1c1c20'))
def favo(k,a,b,tr=(),t1=104,t2=34):
    t=[tx('bee still',a),tx('AND READ A WHILE',b)]+list(tr)
    if t1!=104:t.append(('font-size="104"',f'font-size="{t1}"'))
    if t2!=34:t.append(('font-size="34"',f'font-size="{t2}"'))
    var(k,'bee-still',t)
favo('bee-kind','bee kind','TO EVERY PAGE'); favo('just-bee','just bee','AND TURN THE PAGE')
favo('oh-honey','oh, honey','ONE MORE PAGE',(('#f2a81d','#e08e6b'),('#f6bf55','#edb196'),('#f9d88a','#f3cdb9'),('#e8952a','#cf7452'),('#fbe6b4','#f8e0d3'),('#fbeed2','#fbf1ea')))
favo('busy-bee','busy bee','BUSY READING',(('#f2a81d','#8fa88b'),('#f6bf55','#adc0a7'),('#f9d88a','#cbd8c4'),('#e8952a','#71906f'),('#fbe6b4','#dfe7d9'),('#fbeed2','#f3f5ec')))
favo('sweet-as-honey','sweet','AS HONEY')
def flor(k,l1,l2,l3,pal=None,t=92,t3=56):
    r=[tx('bloom at',l1),tx('your own',l2),tx('PACE',l3)]
    if t!=92:r.append(('font-size="92"',f'font-size="{t}"'))
    if t3!=56:r.append(('font-size="56"',f'font-size="{t3}"'))
    if pal:r+=list(zip(('#eef0e4','#46573f','#d98c74','#a9b9d0','#f3d9a4','#b1674f'),pal))
    var(k,'bloom',r)
flor('grow-slowly','grow','slowly','AND STRONG',('#f8ece6','#6b3f48','#b8606a','#e3b0a4','#f1d3a0','#a4505a'),t3=40)
flor('wild-and-free','wild','and free','ALWAYS',('#fdf3d9','#5a5320','#e2a83c','#d97f4e','#f6e2a0','#b56a2a'),t3=46)
flor('this-too-shall-pass','this too','shall','PASS',('#e7edf2','#33475c','#6f8fb0','#b9a3c9','#e9d9b4','#54708c'))
flor('for-you-mom','to the','best','MOM',('#fbe9ec','#7a3b4e','#cf6f86','#d9b3c4','#f4d6b0','#b34f69'))
flor('para-minha-mae','para a','melhor','MÃE',('#fbe9ec','#7a3b4e','#cf6f86','#d9b3c4','#f4d6b0','#b34f69'))
flor('thank-you-teacher','thank you','for helping','ME GROW',('#eaf1e6','#33553b','#d98c74','#8fb3a0','#f3d9a4','#a65a3e'),84,46)
flor('grandma-garden',"grandma's",'garden','OF STORIES',('#f3eef7','#54406b','#9a7fb8','#a9b9d0','#ecd3b4','#7b5b9c'),84,40)
def bosq(k,a,b,c,pal=None,tb=64):
    r=[tx('lost',a),tx('in a good',b),tx('book',c)]
    if tb!=64:r.append(('font-size="64"',f'font-size="{tb}"'))
    if pal:r+=list(zip(('#e9e2cf','#cfd6c4','#9fb09d','#f8eccb','#b7c3b2','#8ea38f','#647f6c','#3f5a4b'),pal))
    var(k,'lost-in-a-book',r)
bosq('into-the-woods','into','the quiet','woods',('#f3dfcb','#ecc6a6','#d8a283','#fbe9c4','#d9b096','#bd8468','#955a48','#5f3631'))
bosq('find-the-quiet','find','your own','quiet',('#dfe6ee','#c3d0de','#9fb2c8','#f6f1df','#b4c3d4','#8aa0b8','#5f7a96','#34495f'))
bosq('the-mountains','hello','from the','trees',('#efe6d2','#d9dcc0','#b3bd8f','#f7e9b8','#c3caa3','#9aa873','#6f8150','#445433'))
bosq('winter-reading','winter','reading','days',('#f3f4f6','#e2e7ec','#cbd5de','#fffaf0','#d3dce4','#afbfcc','#7f97a8','#47606f'),60)
def carta(k,w,a,b,tam=268,cor=None):
    r=[tx('saudade',w),tx('a falta que',a),tx('você me faz',b)]
    if tam!=268:r.append(('font-size="268"',f'font-size="{tam}"'))
    if cor:r+=list(zip(('#2f6b4f','#e4b23f','#2f568f'),cor))
    var(k,'saudade',r)
it=('#3f7a55','#e8d9b8','#b8463c'); mx=('#2f7a5e','#e4a23f','#b0403f'); fr=('#33507f','#e6d7b6','#a93f45')
carta('cafune','cafuné','carinho','no cabelo',300); carta('aconchego','aconchego','colo, casa','e café',214); carta('gratidao','gratidão','por tudo','e por tanto',250)
carta('wanderlust','wanderlust','the world','is waiting',206,fr); carta('amore','amore','la vita','è bella',310,it); carta('dolce-vita','dolce vita','piano,','piano',236,it)
carta('gracias','gracias','de todo','corazón',290,mx); carta('te-quiero','te quiero','mucho,','mucho',260,mx); carta('merci','merci','mille','fois',330,fr); carta('mon-amour','mon amour','pour','toujours',216,fr)
carta('salamat','salamat','sa lahat','ng saya',280,('#2f568f','#e4b23f','#b0403f')); carta('mahal-kita','mahal kita','araw','araw',222,('#2f568f','#e4b23f','#b0403f')); carta('slainte','sláinte','to your','health',300,('#3f7a55','#e4b23f','#2f6b4f')); carta('mi-isla','mi isla','Puerto','Rico',330,('#b0403f','#e8d9b8','#2f568f'))
def vit(k,l,ref,pal=None,s=(96,60,56)):
    r=[tx('Be still',l[0]),tx('and know',l[1]),tx('that I am God',l[2]),tx('PSALM 46:10',ref)]
    for a,b in zip((96,60,56),s):
        if a!=b:r.append((f'font-size="{a}"',f'font-size="{b}"'))
    if pal:r+=list(zip(('#6d8fa8','#8fb0bd','#b9cfd0','#c97f5e','#9c5f6a','#7d9c86'),pal))
    var(k,'be-still',r)
az=('#4f79a8','#7fa3c6','#b7cfe2','#d6a765','#6a83b0','#8fb0a8'); rs=('#b5707e','#d39aa0','#ecccc8','#c98a5a','#8c5a78','#a9a07c'); vd=('#5c8a72','#86ab92','#c3d6bf','#d2a45a','#7a8f5a','#4f7f86')
vit('love-never-fails',['Love','never','fails'],'1 COR 13:8',rs,(96,64,64)); vit('the-lord-is-my-shepherd',['The Lord','is my','shepherd'],'PSALM 23:1',vd,(84,60,64)); vit('faith-hope-love',['Faith','hope and','love'],'1 COR 13:13',az,(96,60,64))
vit('o-senhor-e-o-meu-pastor',['O Senhor','é o meu','pastor'],'SALMO 23:1',vd,(80,60,64)); vit('be-strong',['Be strong','and of good','courage'],'JOSHUA 1:9',az,(76,54,60)); vit('tudo-posso',['Tudo','posso naquele','que me fortalece'],'FILIPENSES 4:13',rs,(96,48,42))
def onda(k,l,pal=None,s=(84,72)):
    r=[tx('slowly,',l[0]),tx('page by',l[1]),tx('page',l[2])]
    if s!=(84,72): r+=[('font-size="84"',f'font-size="{s[0]}"'),('font-size="72"',f'font-size="{s[1]}"')]
    if pal:r+=list(zip(('#f3dcc6','#f8ebdb','#c8503f','#4d6680','#2f4b6e','#365577'),pal))
    var(k,'page-by-page',r)
onda('breathe',['breathe','and','read'],('#e8dff0','#f5eef7','#b4708c','#7a6a96','#55487a','#63568a'),(78,72)); onda('one-day',['one day','at a','time'],('#dcebe6','#eef6f1','#d98a5b','#5c8a86','#2f625f','#3b716d'),(80,72)); onda('ganbatte',['ganbatte','you can','do it'],None,(68,62))
K=[k for k in A.D if not k.startswith('pet-')]+list(V)
def svgk(k):
    o=out(k); return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 2100" width="100%" height="100%" style="display:block">'+o.replace('id="','id="'+k+'_').replace('url(#','url(#'+k+'_')+'</svg>'
if __name__=='__main__':
    print(len(K))
    for a in range(0,len(K),16):
        A.shot('<div style="padding:16px;background:#ddd;display:flex;flex-wrap:wrap;gap:14px;width:1920px">'+''.join(f'<div style="width:222px;height:666px">{svgk(k)}</div>' for k in K[a:a+16])+'</div>',f'/tmp/g{a//16}.png',1920,1380)
