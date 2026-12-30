"""Recorta um pedaço da capa (caixa em pixels de 1060x1484) para o desenho de dentro, quando o recorte da cena inteira não fica limpo."""
import sys,json,numpy as np
from PIL import Image
from scipy import ndimage as nd
from rembg import remove,new_session
import novos as V
S={m:new_session(m) for m in('isnet-general-use','u2net')}
def corta(slug,box,modelo='isnet-general-use'):
    im=Image.open(f'gpt/ct/CT-{V.P[slug][0]}.png').convert('RGB'); k=im.width/1060; im=im.crop(tuple(int(v*k) for v in box)); a=np.asarray(remove(im,session=S[modelo]).getchannel('A')).astype(float)
    a=np.clip((a-50)*1.5,0,255); m=a>110; m=nd.binary_fill_holes(m); l,n=nd.label(nd.binary_dilation(m,iterations=4)); s=np.bincount(l.ravel()); s[0]=0; ok=(l==s.argmax()); a=np.where(nd.binary_erosion(m,iterations=3),255,a)*ok
    o=Image.fromarray(np.dstack([np.asarray(im),a.astype(np.uint8)]),'RGBA'); o=o.crop(o.getchannel('A').point(lambda v:255 if v>60 else 0).getbbox()); return o
if __name__=='__main__':
    B=json.load(open(sys.argv[1])); m=Image.new('RGB',(2400,310*((len(B)*2+15)//16)),'white')
    for i,(s,b) in enumerate(B.items()):
        for j,md in enumerate(S):
            o=corta(s,b,md); o.save(f'/tmp/rc-{s}-{j}.png'); t=o.copy(); t.thumbnail((145,300)); n=i*2+j; m.paste(t,(n%16*150,n//16*310),t)
    m.save('/tmp/rc.png')
