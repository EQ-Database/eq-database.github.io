import re,sys
n=sys.argv[1]; s=open(n+'.body').read().split('<!--[googlesitekit')[0]
print(re.findall(r'<title>([^<]*)',open(n+'.html').read())[0],re.findall(r'postid-(\d+)',open(n+'.html').read())[:1],re.findall(r'name="description" content="([^"]*)',open(n+'.html').read()))
s=re.sub(r'<svg.*?</svg>',lambda m:'<SVG '+str(set(re.findall(r'<text[^>]*>([^<]*[^\d<℃.][^<]*)</text>',m[0])))+str(re.findall('<title>([^<]*)',m[0])[:2])+'>',s,flags=re.S); s=re.sub(r"<style>.*?</style>",'<STYLE>',s,flags=re.S); s=re.sub(r"<div class='b'>.*?</div>",'',s)
s=re.sub(r"<table class='eqh-tt'>.*?</table>",lambda m:'<TABLE '+str(re.findall(r'<th>([^<\d]+)</th>',m[0]))+'>',s,flags=re.S)
s=re.sub(r'(\[\[?-?\d+\.\d+, ?-?\d+[^;]{400})[^;]*;',r'\1 ...DATA...;',s)
s=re.sub(r' class="wp-block-(paragraph|heading|list)"| width="\d+" height="\d+"','',s)
print(re.sub(r'\n{2,}','\n',s))
