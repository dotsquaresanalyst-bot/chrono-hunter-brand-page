import re,base64,urllib.request,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s=open('src.html').read()
css=open('fonts/fonts.css').read();out=[]
seen={}
for b in re.findall(r'/\* latin \*/\s*(@font-face \{.*?\})',css,re.S):
    u=re.search(r'url\((.*?)\)',b).group(1);f='fonts/font-'+re.sub(r'\W','',u)[-40:]
    if not os.path.exists(f): open(f,'wb').write(urllib.request.urlopen(u).read())
    fam=re.search(r"family: '(.*?)'",b).group(1);sty=re.search(r'style: (\w+)',b).group(1);wt=int(re.search(r'weight: (\d+)',b).group(1))
    seen.setdefault((fam,sty,f),[]).append(wt)
for (fam,sty,f),w in seen.items():
    d=base64.b64encode(open(f,'rb').read()).decode()
    ws=str(w[0]) if len(w)==1 else f'{min(w)} {max(w)}'
    out.append(f'@font-face{{font-family:"{fam}";font-style:{sty};font-weight:{ws};font-display:swap;src:url(data:font/woff2;base64,{d}) format("woff2")}}')
s=s.replace('{{fonts}}','\n'.join(out))
ar='<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M2 8h11M9 4l4 4-4 4"/></svg>'
al='<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M14 8H3M7 4 3 8l4 4"/></svg>'
s=s.replace('{{ar}}',ar).replace('{{al}}',al)
s=re.sub(r'\{\{icon:(\w+)\}\}',lambda m:re.search(r'<path.*?/>',open(f'icons/{m[1]}.svg').read())[0],s)
s=re.sub(r'\{\{img:([\w-]+)\}\}',lambda m:'data:image/webp;base64,'+base64.b64encode(open(f'img/{m[1]}.webp','rb').read()).decode(),s)
open('../index.html','w').write(s);print(len(s)//1024,'KB',len(out),'fonts')
