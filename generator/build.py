from tr import *
import json, os, sys, segno
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools import subset
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
HERE=os.path.dirname(os.path.abspath(__file__)); PROF=os.path.join(HERE,'..','assets')
SITE=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'..','..','agressiveruiner.github.io','me')
FONT=os.path.join(HERE,'Onest.ttf')
URL='https://agressiveruiner.github.io/me/'; TRON='THxgdxjkn5TATXSSLjK8nCC6neEKLjvKNB'
BG,PANEL,LINE,TXT,DIM,CLAY='#191919','#222222','#303030','#EFEFEF','#9C9C9C','#D97757'
GH='https://github.com/AgressiveRuiner/'
I={ # иконки 24x24, линия
'clipcopilot':'M9 4.5H6.5A1.5 1.5 0 0 0 5 6v13.5A1.5 1.5 0 0 0 6.500 21h11a1.500 1.500 0 0 0 1.500-1.500V6a1.500 1.500 0 0 0-1.500-1.500H15M9 3h6v3.500H9zM8.500 11.500h7M8.500 15.500h4.500',
'textcopilot':'M4 18 9 5.500 14 18M5.700 14h6.600M15.500 17l2 2 4-5',
'dmx-master':'M6 3v18M12 3v18M18 3v18M3.500 8h5M9.500 15h5M15.500 10h5',
'captive-auto':'M3 9.500a13 13 0 0 1 18 0M6.300 13a8.300 8.300 0 0 1 11.400 0M9.500 16.500a3.700 3.700 0 0 1 5 0M12 19.800v.01',
'nekodrop-bar':'M5 20V5l4 3.500h6L19 5v15zM9.500 13v1M14.500 13v1M11 16.500l1 .7 1-.7',
'leveler':'M4 10v4M8 7v10M12 4v16M16 7v10M20 10v4',
'sharkpult':'M4.500 15v-2.500a7.500 7.500 0 0 1 15 0V15M4.500 14h3v5.500h-1.500a1.500 1.500 0 0 1-1.500-1.500zM19.500 14h-3v5.500h1.500a1.500 1.500 0 0 0 1.500-1.500z',
'clay-panel':'M4 7h9M17 7h3M15 5v4M4 12h3M11 12h9M9 10v4M4 17h9M17 17h3M15 15v4',
'winrust-clay':'M12 3.500s6.500 6.700 6.500 11a6.500 6.500 0 0 1-13 0c0-4.300 6.500-11 6.500-11zM12 17.500a3 3 0 0 0 3-3',
'telegram-clay':'M20.500 4.500 3.500 11.500l5 2 2 6 3-4 4.500 3.500zM8.500 13.500l7-4.500'}
P=[('clipcopilot','ClipCopilot',GH+'clipcopilot','Windows 11, Rust'),('textcopilot','TextCopilot',GH+'textcopilot','Windows 11, Rust'),
('dmx-master','DMX Master','https://agressiveruiner.github.io/',None),('captive-auto','captive-auto',GH+'captive-auto',None),
('nekodrop-bar','nekodrop-bar',GH+'nekodrop-bar','Windows, Rust'),('leveler','Leveler',GH+'leveler','Windows 10/11, Rust'),('sharkpult','SharkPult',GH+'sharkpult','Windows 10/11, Rust'),('clay-panel','ClayPanel',GH+'clay-panel','Windows 11, Rust'),('winrust-clay',None,GH+'winrust-clay',None),('telegram-clay',None,GH+'telegram-clay',None)]
name=lambda s,nm,i: nm or T['n-'+s][i]
f=TTFont(FONT); o=subset.Options(); o.flavor='woff2'; o.layout_features=['kern','liga','mark','ccmp','locl']
s=subset.Subsetter(o); s.populate(unicodes=[*range(0x20,0x7f),*range(0x410,0x450),0x401,0x451,0xab,0xbb,0xa0,0x102,0x103,0xc2,0xe2,0xce,0xee,0x218,0x219,0x21a,0x21b,0x2019]); s.subset(f); f.flavor='woff2'; f.save(f'{SITE}/onest.woff2')
W={w:instantiateVariableFont(TTFont(FONT),{'wght':w}) for w in(400,600)}
def text(w,s,x,y,size,fill):
    f=W[w]; gs=f.getGlyphSet(); cm=f.getBestCmap(); k=size/f['head'].unitsPerEm; pen=SVGPathPen(gs,lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'))
    for c in s:
        g=gs[cm[ord(c)]]; g.draw(TransformPen(pen,(k,0,0,-k,x,y))); x+=g.width*k
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>',x
def qr(data):
    m=[list(r) for r in segno.make(data,error='m',micro=False).matrix]; n=len(m)
    eye=lambda r,c:(r<7 and c<7)or(r<7 and c>=n-7)or(r>=n-7 and c<7)
    # соседние модули в строке сливаются в одну скруглённую полоску
    out=[]
    for r in range(n):
        c=0
        while c<n:
            if m[r][c] and not eye(r,c):
                e=c
                while e<n and m[r][e] and not eye(r,e): e+=1
                out.append(f'<rect x="{c}" y="{r}" width="{e-c}" height="1" rx=".3"/>'); c=e
            else: c+=1
    for y,x in((0,0),(0,n-7),(n-7,0)):
        out.append(f'<path fill-rule="evenodd" d="M{x+1.6} {y}h3.8a1.6 1.6 0 0 1 1.6 1.6v3.8a1.6 1.6 0 0 1-1.6 1.6h-3.8a1.6 1.6 0 0 1-1.6-1.6v-3.8a1.6 1.6 0 0 1 1.6-1.6zM{x+1.8} {y+1}a.8.8 0 0 0-.8.8v3.4a.8.8 0 0 0 .8.8h3.4a.8.8 0 0 0 .8-.8v-3.4a.8.8 0 0 0-.8-.8z"/><rect x="{x+2}" y="{y+2}" width="3" height="3" rx=".7" fill="#B4532F"/>')
    return n,f'<g fill="{BG}">{"".join(out)}</g>'
n,site=qr(URL); k,tron=qr(TRON); F=n+8
box=lambda n,g,a,l:f'<svg viewBox="-4 -4 {n+8} {n+8}" role="img" data-a="{a}" aria-label="{l}"><rect x="-4" y="-4" width="{n+8}" height="{n+8}" rx="2.2" fill="{TXT}"/>{g}</svg>'
open(f'{SITE}/qr.svg','w',encoding='utf-8',newline='\n').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 {F} {F}" width="{F*20}" height="{F*20}"><rect x="-4" y="-4" width="{F}" height="{F}" fill="{TXT}"/>{site}</svg>')
def icon(s,st=CLAY,w=1.6): return f'<path d="{I[s]}" fill="none" stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
for i,l in enumerate(L):
    nm,x=text(600,'AgressiveRuiner',64,152,86,TXT); a,_=text(400,T['b1'][i],66,212,30,DIM); b,_=text(400,T['b2'][i],66,254,30,DIM)
    u,_=text(400,'agressiveruiner.github.io/me',92,339,26,TXT)
    sfx='' if l=='ru' else '-'+l; sc=296/F
    open(f'{PROF}/banner{sfx}.svg','w',encoding='utf-8',newline='\n').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 420" role="img" aria-label="AgressiveRuiner. {T["desc"][i]}"><rect x="1" y="1" width="1278" height="418" rx="24" fill="{BG}" stroke="{LINE}" stroke-width="2"/>{nm}{a}{b}<rect x="64" y="298" width="640" height="66" rx="20" fill="#2A2A2A" stroke="{LINE}" stroke-width="2"/>{u}<rect x="648" y="309" width="44" height="44" rx="12" fill="{CLAY}"/><path d="M670 342v-21M661 330l9-9 9 9" fill="none" stroke="{BG}" stroke-width="3.500" stroke-linecap="round" stroke-linejoin="round"/><g transform="translate(920 62)"><rect width="296" height="296" rx="20" fill="{TXT}"/><g transform="scale({sc:.4f}) translate(4 4)">{site}</g></g></svg>')
    for s,nme,*_ in P:
        if nme and i: continue
        t,_=text(600,name(s,nme,i),84,69,33,TXT)
        open(f'{PROF}/{s}{sfx}.svg','w',encoding='utf-8',newline='\n').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 116" role="img" aria-label="{name(s,nme,i)}"><rect x="1" y="1" width="338" height="114" rx="20" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/><g transform="translate(26 37) scale(1.75)">{icon(s)}</g>{t}</svg>')
ic=lambda s:f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{icon(s,"currentColor")}</svg>'
def di(key): return f' data-i="{key}"' if key in T else ''
apps=''.join(f'<li><a href="{u}">{ic(s)}<span><b{di("n-"+s)}>{name(s,nm,0)}</b><span{di(s)}>{T[s][0]}</span><small{di("k-"+s)}>{kk or T["k-"+s][0]}</small></span></a></li>' for s,nm,u,kk in P)
t=open(HERE+'/page.html',encoding='utf-8').read()
skip={'b1','b2','intro','site','sqr','bug','lead'}
for a,b in {'I18N':json.dumps({l:{q:v[i] for q,v in T.items() if q not in skip} for i,l in enumerate(L)},ensure_ascii=False,separators=(',',':')),'QR':box(n,site,'qrA',T['qrA'][0]),'TRONQR':box(k,tron,'qrB',T['qrB'][0]),'APPS':apps,'URL':URL,'TRON':TRON,**{'t:'+q:v[0] for q,v in T.items()}}.items(): t=t.replace('{{'+a+'}}',b)
assert '{{' not in t
open(f'{SITE}/index.html','w',encoding='utf-8',newline='\n').write(t)
files={'ru':'README.md','en':'README.en.md','ro':'README.ro.md'}
for i,l in enumerate(L):
    U=URL if l=='ru' else f'{URL}?lang={l}'; S=U+'#support'; sfx='' if l=='ru' else '-'+l
    sw=' | '.join(f'<b>{NAME[x]}</b>' if x==l else f'<a href="{GH}AgressiveRuiner/blob/main/{files[x]}">{NAME[x]}</a>' for x in L)
    rows='\n'.join(f'<tr><td><a href="{u}"><img src="assets/{s}{"" if nm else sfx}.svg" width="230" alt="{name(s,nm,i)}"></a></td><td>{T[s][i]}</td></tr>' for s,nm,u,_ in P)
    need='**'+T['need'][i]+'**'+('\n\n'+'<br>\n'.join(T['need'][j] for j in(1,2)) if l=='ru' else '')
    open(f'{PROF}/../{files[l]}','w',encoding='utf-8',newline='\n').write(f"""<p>{sw}</p>

<a href="{U}"><img src="assets/banner{sfx}.svg" width="100%" alt="AgressiveRuiner. {T['desc'][i]}"></a>

{T['intro'][i]}

{T['site'][i].format(U=U)}

## {T['give'][i]}

{need}

{T['usdt'][i]}

```
{TRON}
```

{T['sqr'][i].format(S=S)}

## {T['apps'][i]}

<table>
{rows}
</table>

{T['bug'][i]}
""")
