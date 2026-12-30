import sys,cartas as K, arte as A, linguas as G
L=sys.argv[1:]; n=len(L); w=min(10,n); q=lambda x:f'<div style="width:235px;height:329px">{x}</div>'
A.shot(G.css()+f'<div style="display:flex;flex-wrap:wrap;gap:8px;width:{w*243}px;background:#a89b8a">'+''.join(''.join(q(f(*a)) for a,f in x) for x in([((s,'en'),K.svg) for s in L],[((s,'ru'),K.svg) for s in L],[((s,'pt'),K.miolo) for s in L],[((s,),K.esquerda) for s in L]))+'</div>'+G.JS,'/tmp/pl.png',w*243,337*4*((n+w-1)//w),1)
