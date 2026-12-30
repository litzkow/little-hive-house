"""Marca-páginas de lugares: a pintura do ChatGPT (sem texto), com o nome e a frase do lugar em cada língua.
1 para 3 vira 2 para 7 continuando o céu para cima (nada é cortado dos lados); se o topo tem desenho, corta um pouco dos lados."""
import html,pathlib,base64
from PIL import Image
import numpy as np
import linguas as G, arte as A
AQ=pathlib.Path('/home/claude/papel')
# código: slug, cor da letra, y do nome, continuar o céu?, {língua: (nome, frase)}
L={
'MPU-001':('new-york','#6b3a22',300,True,{'en':('New York','the city that never sleeps'),'pt':('Nova York','a cidade que nunca dorme'),'es':('Nueva York','la ciudad que nunca duerme'),'fr':('New York','la ville qui ne dort jamais'),'fil':('New York','ang lungsod na hindi natutulog'),'vi':('New York','thành phố không ngủ'),'zh':('纽约','不夜城'),'ko':('뉴욕','잠들지 않는 도시'),'ru':('Нью-Йорк','город, который никогда не спит'),'ar':('نيويورك','المدينة التي لا تنام')}),
'MPU-003':('san-francisco','#3d5266',300,True,{'en':('San Francisco','the city by the bay'),'pt':('San Francisco','a cidade da baía'),'es':('San Francisco','la ciudad de la bahía'),'fr':('San Francisco','la ville de la baie'),'fil':('San Francisco','ang lungsod sa tabi ng look'),'vi':('San Francisco','thành phố bên vịnh'),'zh':('旧金山','海湾之城'),'ko':('샌프란시스코','만을 품은 도시'),'ru':('Сан-Франциско','город у залива'),'ar':('سان فرانسيسكو','المدينة على الخليج')}),
'MPU-004':('nashville','#3c5232',385,False,{'en':('Nashville','Music City'),'pt':('Nashville','a cidade da música'),'es':('Nashville','la ciudad de la música'),'fr':('Nashville','la ville de la musique'),'fil':('Nashville','ang lungsod ng musika'),'vi':('Nashville','thành phố âm nhạc'),'zh':('纳什维尔','音乐之城'),'ko':('내슈빌','음악의 도시'),'ru':('Нэшвилл','город музыки'),'ar':('ناشفيل','مدينة الموسيقى')}),
}
import lugares_eua as _E, ceu as _C
for _k in _E.F:
    _s,_t=_E.nomes(_k); L['MPU-'+_k]=(_s,None,250,None,_t)
# as flores e cenas do ChatGPT com as frases: o nome é a frase inteira
FRASES={'MPR-001':('bloom','bloom|at your own|pace'),'MPR-002':('grow-slowly','grow slowly|and strong'),'MPR-003':('wild-and-free','wild|and free'),'MPR-004':('this-too-shall-pass','this too|shall pass'),'MPR-005':('for-you-mom','to the|best mom'),'MPR-006':('thank-you-teacher','thank you for|helping me|grow'),'MPR-007':('grandma-garden','grandma’s|garden of|stories'),'MPR-008':('breathe','breathe|and read')}
for _k,(_s,_e) in FRASES.items(): L[_k]=(_s,None,330,None,{'en':(_e,''),**{l:(v,'') for l,v in G.FR[_s].items()}})
AJ={}   # código: y do nome, quando o motivo começa mais em cima
def cor(cod):
    """Letra clara em céu escuro; em céu claro, a cor mais escura da própria arte."""
    if L[cod][1]: return L[cod][1]
    a=np.asarray(Image.open(fundo(cod)).convert('RGB').resize((60,210))).astype(float); y=L[cod][2]//10; c=np.median(a[y-6:y+18,8:52].reshape(-1,3),axis=0)
    if c.mean()<140: return '#fff1d6'
    b=a.reshape(-1,3); e=b[b.mean(1)<np.percentile(b.mean(1),12)].mean(0); e=e*min(1,(36 if c.mean()<180 else 54)/max(e.mean(),1)); return '#%02x%02x%02x'%tuple(int(v) for v in e)
def fundo(cod):
    f=AQ/'gpt'/f'{cod}-2x7.png'
    if f.exists(): return f
    if L[cod][3] is None: im=_C.flor(int(cod[4:])) if cod[:3]=='MPR' else _C.certo(int(cod[4:])); im=_C.topo(im) if cod=='MPU-005' else im; im.resize((900,3150),Image.LANCZOS).save(f); return f
    im=Image.open(AQ/'gpt'/f'{cod}.png').convert('RGB'); w,h=im.size; assert w/h<.36,(cod,im.size,'larga demais')
    if L[cod][3]:
        alvo=round(w*3.5); falta=alvo-h; a=np.asarray(im).astype(float); topo=a[:falta][::-1]   # o céu espelhado: a pincelada continua
        b=np.concatenate([topo,a]); im=Image.fromarray(b.astype('uint8'))
    else:
        nw=round(h*2/7); x=(w-nw)//2; im=im.crop((x,0,x+nw,h))
    im.resize((900,3150),Image.LANCZOS).save(f); return f
def meio(f):
    """Frase comprida em duas linhas parecidas."""
    if len(f)<=21 or ' ' not in f: return f
    i=min((m for m in range(len(f)) if f[m]==' '),key=lambda m:abs(m-len(f)/2)); return f[:i]+'|'+f[i+1:]
def svg(cod,l):
    slug,c,y,_,t=L[cod]; c=cor(cod); y=AJ.get(cod,y); nome,frase=t[l]
    if cod in FRASES:
        f=G.FON.get(l,'play'); it='italic' if f=='play' else 'normal'
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 2100" width="100%" height="100%" style="display:block"><image href="file://{fundo(cod)}" width="600" height="2100" preserveAspectRatio="none"/><g class="cabe" data-w="450" data-h="320" data-x="300" data-y="{y}" data-l="{l}" data-t="{html.escape(nome)}" font-family="{f}" font-style="{it}" font-weight="{600 if f=="play" else 700}" fill="{c}" text-anchor="middle"></g></svg>'
    frase=meio(frase) if l not in ('zh','ko') else frase; f=G.FON.get(l,'play'); it='italic' if f=='play' else 'normal'; b=600 if f=='play' else 700
    e=lambda x:html.escape(x); g=G.FON
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 2100" width="100%" height="100%" style="display:block"><image href="file://{fundo(cod)}" width="600" height="2100" preserveAspectRatio="none"/>'\
     f'<g class="cabe" data-w="470" data-h="{230 if len(nome)>13 and l not in ("zh","ko","ar") else 150}" data-x="300" data-y="{y}" data-l="{l if len(nome)>13 and l not in ("zh","ko","ar") else "zh"}" data-t="{e(nome)}" font-family="{f}" font-style="{it}" font-weight="{b}" fill="{c}" text-anchor="middle"></g>'\
     f'<g class="cabe frase" data-max="46" data-w="430" data-h="120" data-x="300" data-y="{y+(150 if len(nome)>13 and l not in ("zh","ko","ar") else 118)}" data-l="{l}" data-t="{e(frase)}" font-family="{f}" font-style="{it}" font-weight="{b}" fill="{c}" text-anchor="middle"></g></svg>'
def verso(cod,l):
    im=Image.open(fundo(cod)).resize((1,7)); p=[im.getpixel((0,i)) for i in range(7)]; c=cor(cod); claro=c=='#fff1d6'; r=lambda c,k:'#%02x%02x%02x'%tuple(int(v*(1-k)+255*k) for v in c)
    return G.papel_verso(l,r(p[1] if claro else p[0],.86 if claro else .62),'#%02x%02x%02x'%tuple(int(v*.55) for v in p[0]) if claro else c)
