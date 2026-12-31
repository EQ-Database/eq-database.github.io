#!/usr/bin/env python3
"""英語記事の道具。どのフォルダからでも使える。
  eq.py fetch 名前 URL   日本語記事を work/ に取り込み、本文を表示する
  eq.py show 名前        取り込んだ本文をもう一度表示する
  eq.py build 名前       sources/名前.py から英語版を作り、日本語版と照合し、一覧（index.json）に入れる
"""
import glob, hashlib, importlib, json, os, re, subprocess, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, 'work')
F = re.findall

def body(n):
    return open(n + '.body', encoding='utf-8').read().split('<!--[googlesitekit')[0]

def fetch(n, url):
    if not url.startswith('https://euphorbiaquest.com/'):
        sys.exit('euphorbiaquest.com の記事だけを取り込めます')
    r = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    s = urllib.request.urlopen(r, timeout=30).read().decode('utf-8')
    open(n + '.html', 'w', encoding='utf-8').write(s)
    i = s.find('>', s.find('entry-content')) + 1
    ends = [s.find(x, i) for x in ('wp-block-comments', '<div style="margin-top:var(--wp--preset--spacing--40)', '<!--[googlesitekit-end-of-content]')]
    c = s[i:min(x for x in ends if x > 0)]
    open(n + '.body', 'w', encoding='utf-8').write(re.sub(r'\s*(srcset|sizes|decoding|loading|fetchpriority)="[^"]*"', '', c))
    print('記事番号', F(r'postid-(\d+)', s)[:1], '/ スラッグ', url.rstrip('/').split('/')[-1])
    show(n)

def show(n):
    subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'show.py'), n], check=True)

def build(n):
    sys.path[:0] = [os.path.join(ROOT, 'tools'), os.path.join(ROOT, 'sources')]
    m = importlib.import_module(n)
    h, b, bad = '\n\n'.join(m.B), body(n), []
    noscript = lambda t: re.sub(r'<script>.*?</script>', '', t, flags=re.S)
    links = lambda t: set(F(r'href="([^"]+)"', noscript(t)))
    for i in m.META.get('drop', []):  # 持ち主の了承を得て英語版に載せない写真
        b = re.sub(r'<figure[^>]*>(?:(?!</figure>).)*wp-image-%d"(?:(?!</figure>).)*</figure>' % i, '', b, flags=re.S)
    if F(r'wp-image-(\d+)', b) != F(r'wp-image-(\d+)', h): bad.append('写真の番号か順番が違う')
    if F(r'<img[^>]* src="([^"]+)"', b) != F(r'<img[^>]* src="([^"]+)"', h): bad.append('写真のURLが違う')
    left = set(F(r'[\u3000-\u30ff\u4e00-\u9fff\uff00-\uffef]+', h))
    if left: bad.append('日本語が残っている: %s' % left)
    js = lambda t: [re.sub(r'\s+', ' ', re.sub(r'"[^"]*"|\'[^\']*\'', 'S', re.sub(r'^\s*//.*\n', '', re.sub(r'/\*.*?\*/', '', x, flags=re.S), flags=re.M))) for x in F(r'<script>(.*?)</script>', t, re.S)]
    bj = b
    for x, y in m.META.get('js', []): bj = bj.replace(x, y)  # 英語版だけのスクリプトの直し
    if js(bj) != js(h): bad.append('地図などのスクリプトの作りが変わっている')
    if any('&&' in x for x in F(r'<script>(.*?)</script>', h, re.S)): bad.append('スクリプトに && がある（WordPressで壊れる）')
    print('リンクの違い（理由が説明できるか確かめる）:', links(b) ^ links(h) or 'なし')
    for t in ('<h2', '<li', '<td', '<strong'):
        print(f'  {t[1:]}: 日本語 {b.count(t)} / 英語 {h.count(t)}')
    a = m.META
    miss = [k for k in ('ja', 'ja_slug', 'category', 'title', 'slug', 'desc') if not a.get(k)]
    if miss: bad.append('META に足りない項目: %s' % miss)
    if bad:
        sys.exit('一覧には入れていません:\n- ' + '\n- '.join(bad))
    p = os.path.join(ROOT, 'index.json'); d = json.load(open(p, encoding='utf-8'))
    if a['category'] not in d['categories']: sys.exit('知らないカテゴリー: ' + a['category'])
    raw = h.encode('utf-8'); x = hashlib.sha256(raw).hexdigest()
    for f in glob.glob(os.path.join(ROOT, 'articles', a['slug'] + '.*.html')): os.remove(f)
    open(os.path.join(ROOT, 'articles', f"{a['slug']}.{x[:12]}.html"), 'wb').write(raw)
    e = {k: a[k] for k in ('ja', 'ja_slug', 'slug', 'category', 'title', 'desc')}; e['sha256'] = x
    old = [i for i, o in enumerate(d['articles']) if o['slug'] == a['slug']]
    if old: d['articles'][old[0]] = e
    else: d['articles'].insert(0, e)
    open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
    print('OK:', a['title'], x[:12])

if __name__ == '__main__':
    os.makedirs(WORK, exist_ok=True); os.chdir(WORK)
    cmd, arg = (sys.argv + [''])[1], sys.argv[2:]
    if cmd not in ('fetch', 'show', 'build') or not arg or not all(re.fullmatch(r'[a-z0-9_]+', arg[0]) for _ in [0]): sys.exit(__doc__)
    {'fetch': fetch, 'show': show, 'build': build}[cmd](*arg)
