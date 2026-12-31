"""連載「自生地を読む」（図とスクリプトの多い記事）の英訳の共通部分。
T は「番号|訳」。番号は tools/seg.py work/名前.body で出る順番。決まった文と数字は自動で訳す。"""
import re,hashlib,seg
from html.parser import HTMLParser
J=' (in Japanese)'
SP='tortirama fusca louwii braunsii pentops obesa multiceps brevirama esculenta meloformis cumulata gamkensis globosa'.split()
SPJ='トルチラマ フスカ ロウウィー ブラウンシー ペントプス オベサ ムルチセプス ブレビラマ エスクレンタ メロフォルミス クムラタ ガムケンシス グロボーサ'.split()
TOWN=dict(ポートノロス='Port Nolloth',スプリングボック='Springbok',ケンハート='Kenhardt',プリスカ='Prieska',ブルームフォンテーン='Bloemfontein',マセル='Maseru',ダーバン='Durban',ケープタウン='Cape Town',ウィットサンド='Witsand',レインズバーグ='Laingsburg',サザーランド='Sutherland',グラーフライネット='Graaff-Reinet',ポートエリザベス='Port Elizabeth',オウツフルン='Oudtshoorn',アピントン='Upington',大西洋='Atlantic Ocean',インド洋='Indian Ocean',レソト='Lesotho',ナミビア='Namibia',ボツワナ='Botswana')
REL={'南アフリカの地形と標高：大断崖と内陸高原':'Landforms and elevation of South Africa: the Great Escarpment and the interior plateau','南アフリカの雨の季節：冬雨・夏雨・通年':'Rainy seasons in South Africa: winter, summer and year-round rain','南アフリカの気温：冬の夜の冷え込みと夏の昼の暑さ':'Temperature in South Africa: cold winter nights and hot summer days','南アフリカの岩石：氷河・海・川が残した土地':'Rocks of South Africa: land left by ice, sea and rivers','南アフリカの土：雨の少ない西はアルカリ性、東は酸性':'Soils of South Africa: alkaline in the dry west, acidic in the east','南アフリカの植生：とげの茂みとカルーの平原':'Vegetation of South Africa: thorny thicket and the Karoo plains','日本の気候と自生地の気候をくらべる':'Comparing the climate of Japan with the habitats'}
C=dict(TOWN)
C.update({f'<a1>{k}</a>':f'<a1>{v}</a>{J}' for k,v in REL.items()})
C.update({f'<a1>{k}</a>':f'<a1><em>E. {v}</em></a>{J}' for k,v in zip(SPJ,SP)})
C.update({f'<a1>ユーフォルビア・{k}</a>':f'<a1><em>Euphorbia {v}</em></a>{J}' for k,v in zip(SPJ,SP)})
C['<a1>オベサ<span2>（シンメトリカを含む）</span></a>']='<a1><em>E. obesa</em><span2><br>(incl. <em>symmetrica</em>)</span></a>'+J
C['<span1>記録地点を表示：</span>'+''.join(f'<button{i+2}>{k}</button>' for i,k in enumerate(SPJ))+'<button15>すべて</button>']='<span1>Show records: </span>'+''.join(f'<button{i+2}><em>{k}</em></button>' for i,k in enumerate(SP))+'<button15>All</button>'
C['月']='month'
C.update({'種':'Species','町':'Town','標高':'Elevation','年降水量':'Annual rainfall','記録':'Records','岩石':'Rocks','地層':'Strata','植生':'Vegetation','タイプ産地':'Type locality','（スマホ用）':' (for phones)','参考文献':'References','関連記事':'Related articles','数値について':'About the figures','栽培を考える材料として':'As food for thought in cultivation','図鑑の種の自生地で見る':'The habitats of the species in the field guide',
 'Natural Earth, Admin 0 – Countries (1:50m); Populated Places (1:10m). <a1>naturalearthdata.com</a>（パブリックドメイン）':'Natural Earth, Admin 0 – Countries (1:50m); Populated Places (1:10m). <a1>naturalearthdata.com</a> (public domain)',
 'OpenStreetMap contributors. 町の座標（Nominatim で検索）. <a1>openstreetmap.org/copyright</a>（ODbL）':'OpenStreetMap contributors. Coordinates of towns (searched with Nominatim). <a1>openstreetmap.org/copyright</a> (ODbL)',
 '<em>South Africa Yearbook 2015/16</em>, Geography and climate. 南アフリカ政府ウェブサイトに掲載：<a1>gov.za/about-SA/geography-and-climate</a>':'<em>South Africa Yearbook 2015/16</em>, Geography and climate. On the website of the South African government: <a1>gov.za/about-SA/geography-and-climate</a>',
 'Council for Geoscience (2016) <em>Geologic map of South Africa</em>, 1:1,000,000. Macrostrat による配信データ（CC BY 4.0）：<a1>macrostrat.org</a>':'Council for Geoscience (2016) <em>Geologic map of South Africa</em>, 1:1,000,000. Data distributed by Macrostrat (CC BY 4.0): <a1>macrostrat.org</a>'})
def closing(first): return first+' Data from the habitat do not always lead straight to a way of growing the plant, which is both the difficulty and the interest of it. Please use the “Reading habitats” series as material for thinking about cultivation and enjoying it.'
# 表の中の言葉（長いものから置きかえる）
W={'泥岩・頁岩':'mudstone and shale','砂岩・珪岩':'sandstone and quartzite','ダイアミクタイト':'diamictite','砂・礫などの堆積物':'sand, gravel and other sediments','花崗岩・片麻岩':'granite and gneiss','カルーのドレライト':'Karoo dolerite','ドレライト':'dolerite','溶岩（玄武岩など）':'lava (basalt etc.)','ドロマイト・石灰岩':'dolomite and limestone','その他の古い岩石':'other older rocks','その他':'other','地質図の範囲外':'outside the geological map',
 'トランスヴァール累層群など':'Transvaal Supergroup etc.','エッカ層群':'Ecca Group','ドワイカ層群':'Dwyka Group','ウォーターバーグ層群など':'Waterberg Group etc.','ボーフォート層群':'Beaufort Group','沖積層':'alluvium','ケープ累層群':'Cape Supergroup','アルゴア層群・ウイテンハーヘ層群など':'Algoa and Uitenhage groups etc.','ウイテンハーヘ層群':'Uitenhage Group',
 'ナマ・カルー':'Nama Karoo','ガリープ・カルー':'Gariep Karoo','多肉カルー':'Succulent Karoo','ナマクアランド':'Namaqualand','オールバニ・シケット':'Albany Thicket','フィンボス':'Fynbos','レノスターフェルト':'Renosterveld','カラハリのサバンナ':'Kalahari savanna','ブッシュフェルトなどのサバンナ':'Bushveld and other savanna','海岸と山の森':'coastal and montane forest','草原':'grassland',
 '（観測所）':' (station)','中央値':'median ','冬雨〜通年':'winter to year-round','夏雨〜通年':'summer to year-round','冬雨':'winter','夏雨':'summer','通年':'year-round','シンメトリカは':'<em>symmetrica</em>: ','約':'about ','面積':'Area '}
def num(t):
    t=t.replace('〜','–').replace('％','%').replace('℃','°C').replace('（',' (').replace('）',')').replace('：',': ')
    t=re.sub(r'(\d)(m|mm|km|cm)(?![A-Za-z²])',r'\1 \2',t); t=re.sub(r'(\d)g/kg',r'\1 g/kg',t); return re.sub(r'(<span\d+>) \(',r'\1 (',t)
def auto(k,t):
    if t in C: return C[t]
    m=re.fullmatch(r'(\d+)件',t)
    if m: return m[1]
    for a in sorted(W,key=len,reverse=True): t=t.replace(a,W[a])
    t=num(t)
    if k=='td': t=re.sub(r'(^|<br>)((?:<i\d+></i>)?)([a-z])',lambda m:m[1]+m[2]+m[3].upper(),t)
    return t if not seg.JA.search(t) else None
class Top(HTMLParser):
    """いちばん外側の要素ごとに切り分ける"""
    V='img br input link hr meta path source'.split()
    def run(s,b):
        s.b=b;s.d=0;s.o=[];s.ln=[0]
        for m in re.finditer('\n',b): s.ln.append(m.end())
        s.feed(b); return s.o
    def pos(s): l,c=s.getpos(); return s.ln[l-1]+c
    def handle_starttag(s,t,a):
        if s.d==0: s.st=(t,s.pos())
        if t not in s.V: s.d+=1
    def handle_startendtag(s,t,a): pass
    def handle_endtag(s,t):
        if t not in s.V:
            s.d-=1
            if s.d==0: e=s.b.index('>',s.pos())+1; s.o.append((s.st[0],s.b[s.st[1]:e]))
def nocomment(s): return re.sub(r'<script>.*?</script>',lambda m:re.sub(r'^\s*//.*\n','',re.sub(r'/\*.*?\*/\n?','',m[0],flags=re.S),flags=re.M),s,flags=re.S)
# 英語は文字が長いので、図の文字の位置だけ少し動かす（元, 直し）
MOVE=[('<text x="25.3" y="556.8" font-size="12" fill="#5a6b80" text-anchor="middle"','<text x="4" y="556.8" font-size="12" fill="#5a6b80" text-anchor="start"')]
LES=[("'レソト': [505,418","'レソト': [498,418")]
def BUILD(name,text,fix=(),cut=(),move=()):
    """fix：スクリプトの直し (元, 訳)。cut：残さなくてよいタグの番号 {文の番号: {タグの番号}}"""
    body=nocomment(open(name+'.body',encoding='utf-8').read().split('<!--[googlesitekit')[0])
    for a,b in fix: assert body.count(a)==1,a; body=body.replace(a,b)
    for a,b in MOVE+list(move): assert body.count(a)==1,a; body=body.replace(a,b)
    U=seg.uniq(open(name+'.body',encoding='utf-8').read().split('<!--[googlesitekit')[0]); T={}
    for l in text.strip().split('\n'):
        n,x=l.split('|',1); assert int(n) not in T,n; T[int(n)]=x
    tr={};miss=[]
    for i,(t,w) in enumerate(U.items()):
        s=seg.short(t); x=T.pop(i,None) or auto(w[0][0],s)
        if x is None: miss.append((i,s)); continue
        y,lost=seg.long(x,t); lost-=set(dict(cut).get(i,()))
        assert not lost,(i,'使っていないタグ',lost,x)
        tr[t]=y
    assert not miss,miss; assert not T,('余った訳',T)
    for k,a,b,t in reversed(seg.split(body)):
        x=tr.get(t)
        assert x is not None,t
        if k=='js': assert "'" not in x and '"' not in x,x
        if k[0]=='@': x=re.sub('<[^>]+>','',x)
        body=body[:a]+x+body[b:]
    body=body.replace('℃','°C').replace('％','%').replace('〜','–')
    B=[]
    for t,h in Top().run(body):
        h=re.sub(r' class="wp-block-(paragraph|list)"','',h) if t in('p',) else h
        if t=='p': B.append('<!-- wp:paragraph -->\n'+h+'\n<!-- /wp:paragraph -->')
        elif t=='h2': B.append('<!-- wp:heading -->\n'+h+'\n<!-- /wp:heading -->')
        elif t=='ul' and 'wp-block-list' in h[:40]:
            it=re.findall(r'<li>.*?</li>',h,re.S); B.append('<!-- wp:list -->\n<ul class="wp-block-list">'+'\n\n'.join('<!-- wp:list-item -->\n'+x+'\n<!-- /wp:list-item -->' for x in it)+'</ul>\n<!-- /wp:list -->')
        else: B.append('<!-- wp:html -->\n'+h+'\n<!-- /wp:html -->')
    return B
