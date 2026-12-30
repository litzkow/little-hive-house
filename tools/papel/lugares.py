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
def fundo(cod):
    f=AQ/'gpt'/f'{cod}-2x7.png'
    if f.exists(): return f
    im=Image.open(AQ/'gpt'/f'{cod}.png').convert('RGB'); w,h=im.size; assert w/h<.36,(cod,im.size,'larga demais')
    if L[cod][3]:
        alvo=round(w*3.5); falta=alvo-h; a=np.asarray(im).astype(float); topo=a[:falta][::-1]   # o céu espelhado: a pincelada continua
        b=np.concatenate([topo,a]); im=Image.fromarray(b.astype('uint8'))
    else:
        nw=round(h*2/7); x=(w-nw)//2; im=im.crop((x,0,x+nw,h))
    im.resize((900,3150),Image.LANCZOS).save(f); return f
def svg(cod,l):
    slug,c,y,_,t=L[cod]; nome,frase=t[l]; f=G.FON.get(l,'play'); it='italic' if f=='play' else 'normal'; b=600 if f=='play' else 700
    e=lambda x:html.escape(x)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 2100" width="100%" height="100%" style="display:block"><image href="file://{fundo(cod)}" width="600" height="2100" preserveAspectRatio="none"/>'\
     f'<g class="cabe" data-w="460" data-h="150" data-x="300" data-y="{y}" data-l="zh" data-t="{e(nome)}" font-family="{f}" font-style="{it}" font-weight="{b}" fill="{c}" text-anchor="middle"></g>'\
     f'<g class="cabe frase" data-max="46" data-w="430" data-h="120" data-x="300" data-y="{y+118}" data-l="{l}" data-t="{e(frase)}" font-family="{f}" font-style="{it}" font-weight="{b}" fill="{c}" text-anchor="middle"></g></svg>'
def verso(cod,l):
    im=Image.open(fundo(cod)).resize((1,7)); p=[im.getpixel((0,i)) for i in range(7)]; r=lambda c,k:'#%02x%02x%02x'%tuple(int(v*(1-k)+255*k) for v in c)
    return G.papel_verso(l,r(p[0],.62),L[cod][1])
