"""図やスクリプトの多い記事のための道具。日本語を含む文だけを番号付きで取り出し、訳を元の場所へ戻す。
リンクなどのタグは <a1>…</a>、<x2> のような番号に置きかえる（番号はその文の中での順番）。"""
import re,sys
JA=re.compile('[\u3041-\u30ff\u4e00-\u9fff\u3001-\u301c\uff01-\uff5e]')
BL='p|h2|h3|h4|li|td|th|dt|dd|figcaption|summary|text|title|tspan|button|label|option|caption|desc|b|span|strong|em|a|div'
INL=re.compile(r'<(a|span|i|img|sup|sub|code|tspan|input|button|label)\b([^>]*)>')
def split(body):
    """(種類, 開始, 終了, 中身) の一覧"""
    out=[];taken=[]
    for m in re.finditer(r'<script\b.*?</script>|<style\b.*?</style>',body,re.S):
        taken.append(m.span())
        if m[0].startswith('<script'):
            for k in re.finditer(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'',m[0]):
                g=1 if k[1] is not None else 2
                if JA.search(k[g]): out.append(('js',m.start()+k.start(g),m.start()+k.end(g),k[g]))
    inside=lambda i:any(a<=i<b for a,b in taken)
    for tags in ('p|h2|h3|h4|li|td|th|dt|dd|figcaption|summary|text|title|desc|option|caption','div|button|label|span|b|strong|a'):
        for m in re.finditer(r'<(%s)\b[^>]*>((?:(?!<(?:%s|ul|ol|table|svg|figure|script|style)\b|</\1>).)*)</\1>'%(tags,'p|h2|h3|h4|li|td|th|dt|dd|figcaption|summary|text|title|desc|option|caption|div'),body,re.S):
            if JA.search(re.sub('<[^>]*>','',m[2])) and not inside(m.start()) and not any(a<m.end(2) and m.start(2)<b for _,a,b,_ in out):
                out.append((m[1],m.start(2),m.end(2),m[2]))
    for m in re.finditer(r'\b(alt|aria-label|title|placeholder|data-[a-z-]+)=(["\'])(.*?)\2',body,re.S):
        if JA.search(m[3]) and not inside(m.start()): out.append(('@'+m[1],m.start(3),m.end(3),m[3]))
    return sorted(out,key=lambda x:x[1])
def short(t):
    c=[0]
    def f(m): c[0]+=1; return '<%s%d>'%(m[1],c[0])
    return INL.sub(f,t)
def long(t,src):
    tags=[m[0] for m in INL.finditer(src)]
    use=re.findall(r'<(?:a|span|i|img|sup|sub|code|tspan|input|button|label)(\d+)>',t)
    assert sorted(use)==sorted(set(use)),t
    return re.sub(r'<(a|span|i|img|sup|sub|code|tspan|input|button|label)(\d+)>',lambda m:tags[int(m[2])-1],t),set(range(1,len(tags)+1))-set(map(int,use))
def uniq(body):
    """同じ文は1つにまとめる"""
    d={}
    for k,a,b,t in split(body): d.setdefault(t,[]).append((k,a,b))
    return d
if __name__=='__main__':
    body=open(sys.argv[1]).read().split('<!--[googlesitekit')[0]
    skip=set(open(sys.argv[2]).read().split('\x00')) if len(sys.argv)>2 else set()
    for i,(t,w) in enumerate(uniq(body).items()):
        if t in skip: continue
        print(i,w[0][0]+('*%d'%len(w) if len(w)>1 else ''),short(t).replace('\n','⏎'))
    s=body
    for k,a,b,t in reversed(split(body)): s=s[:a]+s[b:]
    print('のこり:',set(re.findall('.{20}'+JA.pattern+'+.{0,10}',re.sub(r'/\*.*?\*/','',s))))
    # いちばん外側の要素の並び
    from html.parser import HTMLParser
    class T(HTMLParser):
        d=0;o=[]
        def handle_starttag(s,t,a):
            if s.d==0: s.o.append(t+'.'+(dict(a).get('class') or '')[:40])
            if t not in('img','br','input','link','hr','meta','path','source'): s.d+=1
        def handle_endtag(s,t):
            if t not in('img','br','input','link','hr','meta','path','source'): s.d-=1
        def handle_startendtag(s,t,a): pass
    p=T();p.feed(body);print(p.d,p.o)
