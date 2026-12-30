"""Cartões 5 × 7 com a pintura na frente toda (ChatGPT, gpt/ct) e o título nas 10 línguas. A frase de dentro vem de dentro.py."""
import base64,html,io,pathlib
from PIL import Image
import linguas as G, arte as A, dentro as N
LG=N.LG
# arquivo: (nome, tema da loja, frase de dentro, centro x, centro y, largura, altura, cor, títulos)
C={'CT-FORMATURA-01':('graduation-books','family','grad',500,235,820,300,'#26313f','Congratulations, graduate!|Parabéns pela formatura!|¡Felicidades por tu graduación!|Félicitations pour ton diplôme !|Maligayang pagtatapos!|Chúc mừng tốt nghiệp!|毕业快乐！|졸업을 축하해요!|С выпуском!|مبارك التخرّج!'),
'CT-MELHORAS-01':('get-well-tea','kind','getwell',455,290,540,320,'#3f4f33','Get well soon|Melhoras!|Que te mejores pronto|Bon rétablissement|Magpagaling ka|Mau khỏe nhé|早日康复|얼른 나으세요|Выздоравливай!|سلامتك'),
'CT-NATAL-01':('christmas-window','season','season',400,230,640,300,'#24465a','Merry Christmas|Feliz Natal|Feliz Navidad|Joyeux Noël|Maligayang Pasko|Giáng sinh an lành|圣诞快乐|메리 크리스마스|С Рождеством!|عيد ميلاد مجيد'),
'CT-PENSANDO-01':('thinking-of-you','kind','thinking',480,330,500,300,'#29484a','Thinking of you|Pensando em você|Pensando en ti|Je pense à toi|Iniisip kita|Nhớ đến bạn|想念你|당신을 생각하며|Думаю о тебе|أفكّر فيك'),
'CT-PESAMES-01':('sympathy-lilies','kind','sympathy',580,235,600,280,'#2c4460','With love and sympathy|Com carinho e pesar|Con cariño y consuelo|Avec toute notre affection|Taos-pusong pakikiramay|Xin chia buồn cùng bạn|深切慰问|깊은 위로를 전합니다|С любовью и сочувствием|مع المحبة والمواساة'),
'CT-PET-01':('cozy-cat','kind','pet',440,300,560,300,'#5a3d33','Home is where the cat is|Lar é onde o gato está|Mi hogar es donde está el gato|Ma maison, c’est là où est le chat|Ang tahanan ay kung nasaan ang pusa|Nơi nào có mèo, nơi đó là nhà|有猫的地方就是家|고양이가 있는 곳이 집이에요|Дом там, где кот|البيت حيث تكون القطة'),
'CT-PROFESSOR-01':('teacher-pear','thanks','thanks',420,290,560,300,'#4f4030','Thank you, teacher|Obrigado por ensinar|Gracias por enseñar|Merci de m’avoir appris|Salamat po, guro|Cảm ơn thầy cô|谢谢老师|선생님, 감사합니다|Спасибо, учитель|شكرًا يا معلّمي')}
D=pathlib.Path('/home/claude/papel/gpt/ct'); _c={}
def titulo(c,l): return C[c][8].split('|')[LG.index(l)]
def img(c):
    if c not in _c:
        im=Image.open(D/f'{c}.png').convert('RGB'); w,h=im.size
        if c=='CT-PROFESSOR-01': im=im.crop((22,22,w-22,h-22)); w,h=im.size   # tira a moldura pintada na beira
        t=5/7; im=im.crop(((w-h*t)/2,0,(w+h*t)/2,h)) if w/h>t else im.crop((0,(h-w/t)/2,w,(h+w/t)/2))
        b=io.BytesIO(); im.resize((1500,2100),Image.LANCZOS).save(b,'JPEG',quality=95,subsampling=0); _c[c]='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
    return _c[c]
def svg(c,l):
    _,_,_,x,y,w,h,cor,_=C[c]; f=G.FON.get(l,'play'); t=titulo(c,l).replace(' ','|') if l=='zh' else titulo(c,l)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1400" width="100%" height="100%" style="display:block"><image href="{img(c)}" width="1000" height="1400"/><g class="cabe" data-max="{ {"zh":118,"ko":104,"ar":112}.get(l,122)}" data-w="{w}" data-h="{h}" data-x="{x}" data-y="{y}" data-l="{l}" {"direction=rtl" if l=="ar" else ""} data-t="{html.escape(t)}" font-family="{f}" font-style="{"italic" if f=="play" else "normal"}" font-weight="{600 if f=="play" else 700}" fill="{cor}" text-anchor="middle"></g></svg>'
def imagens(so=None):
    R=N.R; P=[(c,l) for c in C if not so or C[c][0] in so for l in LG]; tmp=f'/tmp/carta-{__import__("os").getpid()}.png'
    for a in range(0,len(P),5):
        A.shot(G.css()+'<div style="display:flex;width:2500px">'+''.join(f'<div style="width:500px;height:700px;flex:none">{svg(c,l)}</div>' for c,l in P[a:a+5])+'</div>'+G.JS,tmp,2500,700,3)
        im=Image.open(tmp).convert('RGB')
        for n,(c,l) in enumerate(P[a:a+5]):
            f=im.crop((n*1500,0,n*1500+1500,2100)); nome='card/'+C[c][0]+('' if l=='en' else '-'+l)
            m=Image.new('RGB',(240,240),(255,246,229)); m.paste(f.resize((157,220),Image.LANCZOS),(41,10))
            for pasta,ext,i,kw in(('assets/art/_paper','webp',f.resize((600,840),Image.LANCZOS),{'quality':84,'method':6}),('assets/email/paper','jpg',m,{'quality':84}),('assets/print/_paper','jpg',f,{'quality':93,'subsampling':0,'dpi':(300,300)})):
                q=R/pasta/f'{nome}.{ext}'; q.parent.mkdir(parents=True,exist_ok=True); i.save(q,**kw)
if __name__=='__main__':
    import sys; imagens(sys.argv[1:])
