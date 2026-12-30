import re
JA='https://euphorbiaquest.com'
def P(t): return f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->'
def H(t): return f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{t}</h2>\n<!-- /wp:heading -->'
def UL(items):
    return '<!-- wp:list -->\n<ul class="wp-block-list">'+'\n\n'.join(f'<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->' for i in items)+'</ul>\n<!-- /wp:list -->'
def OL(items): return UL(items).replace('<!-- wp:list -->\n<ul class','<!-- wp:list {"ordered":true} -->\n<ol class').replace('</ul>\n<!-- /wp:list -->','</ol>\n<!-- /wp:list -->')
def TABLE(head,rows):
    return '<!-- wp:table {"hasFixedLayout":false} -->\n<figure class="wp-block-table"><table><thead><tr>'+''.join(f'<th>{x}</th>' for x in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in rows)+'</tbody></table></figure>\n<!-- /wp:table -->'
def COLS(*x): return '<!-- wp:columns -->\n<div class="wp-block-columns">'+'\n\n'.join(f'<!-- wp:column -->\n<div class="wp-block-column">{i}</div>\n<!-- /wp:column -->' for i in x)+'</div>\n<!-- /wp:columns -->'
class Src:
    def PIC(s,i,alt,cap,size='large'):
        return f'<!-- wp:image {{"id":{i},"sizeSlug":"{size}","linkDestination":"none"}} -->\n<figure class="wp-block-image size-{size}"><img src="{s.src(i)}" alt="{alt}" class="wp-image-{i}"/><figcaption class="wp-element-caption">{cap}</figcaption></figure>\n<!-- /wp:image -->'
    def INAT(s,i,obs,who,lic,alt,cap,w=None,note=''):
        """iNaturalist の写真。lic は (URL, 表示名)。w は幅（px）"""
        a=f'"width":"{w}px","height":"auto",' if w else ''
        st=f' style="width:{w}px;height:auto"' if w else ''
        return f'<!-- wp:image {{"id":{i},{a}"sizeSlug":"large","linkDestination":"custom"}} -->\n<figure class="wp-block-image size-large{" is-resized" if w else ""}"><a href="https://www.inaturalist.org/observations/{obs}" target="_blank" rel="noopener"><img src="{s.src(i)}" alt="{alt}" class="wp-image-{i}"{st}/></a><figcaption class="wp-element-caption">{cap}<br>© {ext("https://www.inaturalist.org/people/"+who,who)} / {ext(*lic)} (iNaturalist){"<br>"+note if note else ""}</figcaption></figure>\n<!-- /wp:image -->'
    def WPIC(s,i,alt,cap,w,size='large',center=False):
        """幅を決めた写真"""
        return f'<!-- wp:image {{"id":{i},"width":"{w}px","height":"auto","sizeSlug":"{size}","linkDestination":"none"{",%salign%s:%scenter%s"%(4*(chr(34),)) if center else ""}}} -->\n<figure class="wp-block-image{" aligncenter" if center else ""} size-{size} is-resized"><img src="{s.src(i)}" alt="{alt}" class="wp-image-{i}" style="width:{w}px;height:auto"/><figcaption class="wp-element-caption">{cap}</figcaption></figure>\n<!-- /wp:image -->'
    def __init__(s,n): s.b=open(n+'.body').read().split('<!--[googlesitekit')[0]; s.used=set()
    def src(s,i):
        m=re.search(r'src="([^"]*)" alt="[^"]*" class="wp-image-%d"'%i,s.b); s.used.add(i); return m[1]
    def IMG(s,i,alt,cap,gal=False):
        a='"id":%d,"sizeSlug":"large","linkDestination":"none"'%i+('' if gal else ',"align":"center"')
        c='wp-block-image size-large' if gal else 'wp-block-image aligncenter size-large'
        return f'<!-- wp:image {{{a}}} -->\n<figure class="{c}"><img src="{s.src(i)}" alt="{alt}" class="wp-image-{i}"/><figcaption class="wp-element-caption">{cap}</figcaption></figure>\n<!-- /wp:image -->'
    def GAL(s,imgs):
        return '<!-- wp:gallery {"columns":2,"linkTo":"none"} -->\n<figure class="wp-block-gallery has-nested-images columns-2 is-cropped">'+'\n\n'.join(s.IMG(*x,gal=True) for x in imgs)+'</figure>\n<!-- /wp:gallery -->'
    def CHART(s,reps):
        i=s.b.index("<div class='eqh'>"); j=s.b.index('</script>',s.b.index("(function(){var el=document.getElementById('eqh-map')"))+9
        c=s.b[i:j]
        M='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
        c=re.sub(r'<title>(\d+)月 (最高|最低) (-?\d+)℃</title>',lambda m:f"<title>{M[int(m[1])-1]} {'max' if m[2]=='最高' else 'min'} {m[3]}°C</title>",c)
        common=[("地図を読み込めませんでした。","The map could not be loaded."),("地図を拡大・縮小するには Ctrl キーを押しながらスクロールしてください","Use Ctrl + scroll to zoom the map"),("地図を拡大・縮小するには ⌘ キーを押しながらスクロールしてください","Use ⌘ + scroll to zoom the map"),("地図を動かすには2本の指で操作してください","Use two fingers to move the map"),
         ("<th>降水</th>","<th>Rain (mm)</th>"),("<th>最高</th>","<th>Max (°C)</th>"),("<th>最低</th>","<th>Min (°C)</th>"),(">最高</text>",">Max</text>"),(">最低</text>",">Min</text>"),("<summary>数値の表</summary>","<summary>Table of values</summary>")]
        for a,b in reps+common:
            assert a in c or "summary" in a,a; c=c.replace(a,b)
        c=re.sub(r'(\d)℃',r'\1°C',c)
        left=set(re.findall(r'[\u3040-\u30ff\u4e00-\u9fff（）、。]+',c)); assert not left,left
        return '<!-- wp:html -->\n'+c+'\n<!-- /wp:html -->'
def ext(u,t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def ja(p,t): return f'<a href="{JA}{p}">{t}</a>'
WC='Fick, S.E. &amp; Hijmans, R.J. (2017). WorldClim 2: new 1-km spatial resolution climate surfaces for global land areas. <em>International Journal of Climatology</em> 37(12): 4302–4315.'
CC=ext('https://creativecommons.org/licenses/by/4.0/','CC BY 4.0')
NC=('https://creativecommons.org/licenses/by-nc/4.0/','CC BY-NC 4.0')
AREA='Map: OpenFreeMap (© OpenMapTiles, © OpenStreetMap contributors).'

def POPUP(s):
    """地図の吹き出し（標本・iNaturalist の記録）の決まった文を英語にする。記事だけの文は CHART に書く"""
    b=s.b
    for a,c in [('位置は約25km四方の区画の中心として記録されたもの（2件とも同じ区画）','Position recorded as the centre of a square about 25 km across (both in the same square)'),
     ('位置は約25km四方の区画の中心として記録されたもの','Position recorded as the centre of a square about 25 km across'),
     ('位置は約25km四方の区画（四角の範囲）のどこか','Somewhere within the square shown, about 25 km across'),
     ('位置は所蔵機関が保護のため約10km単位に丸めたもの','Position rounded to about 10 km by the holding institution to protect the plants'),
     ('プレトリア国立植物標本館（PRE）','National Herbarium, Pretoria (PRE)'),('南アフリカ国立植物園標本館（NBG）','Compton Herbarium, Cape Town (NBG)'),
     ('キュー植物園（K）','Royal Botanic Gardens, Kew (K)'),('ロンドン自然史博物館（BM）','Natural History Museum, London (BM)'),('ミズーリ植物園（MO）','Missouri Botanical Garden (MO)'),
     ('ケニア国立植物標本館（EA）','East African Herbarium, Nairobi (EA)'),('スウェーデン自然史博物館（S）','Swedish Museum of Natural History (S)'),('パリ国立自然史博物館（P）','Muséum national d’Histoire naturelle, Paris (P)'),
     ('（所蔵機関の記載なし）','(holding institution not stated)'),('日付なし','no date')]: b=b.replace(a,c)
    b=re.sub(r'標本 ([^<（]*?)ほか ',r'標本 \1et al. ',b)
    b=re.sub(r'iNaturalist の観察（([\d-]+|no date)、([^）]*)）',r'iNaturalist observation (\1, \2)',b)
    b=re.sub(r'標本 ([A-Z][^（<]*?)\s*（([^）]*)）(?=<br>)',r'Specimen \1 (\2)',b)
    b=re.sub(r'ラベル「([^」]*)」',r'Label: “\1”',b)
    s.b=b
def BARE(s,i,alt,w=None,size='large'):
    """説明文のない写真"""
    a=f'"width":"{w}px","height":"auto",' if w else ''
    return f'<!-- wp:image {{"id":{i},{a}"sizeSlug":"{size}","linkDestination":"none"}} -->\n<figure class="wp-block-image size-{size}{" is-resized" if w else ""}"><img src="{s.src(i)}" alt="{alt}" class="wp-image-{i}"'+(f' style="width:{w}px;height:auto"' if w else '')+'/></figure>\n<!-- /wp:image -->'
OFM='（© OpenMapTiles、© OpenStreetMap contributors）。'
CLICK='Click a point to see details of the record. Use +/− to zoom. '
TT='Average monthly maximum and minimum temperatures, '
TIP='Temperatures are monthly average maximums and minimums; touch a point to see its value. '
WCT='WorldClim 2.1 (1970–2000 normals, grid of about 4.5 km; Fick &amp; Hijmans 2017)'
COLD='Because these are monthly averages, the actual cold is more severe.'
def POWO(sp,auth,date,u): return f'Royal Botanic Gardens, Kew. (n.d.). <em>{sp}</em> {auth}. Plants of the World Online. Retrieved {date}, from '+ext(u,u)
WDS='White, A., Dyer, R.A. &amp; Sloane, B.L. (1941). <em>The Succulent Euphorbieae (Southern Africa)</em>. pp. '
BRU='Bruyns, P.V. (2022). <em>Euphorbia in Southern Africa</em>. pp. '
