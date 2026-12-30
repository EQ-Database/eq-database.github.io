from lib import *
import re
s=Src('obesa')
def INAT(i,size,w,obs,who,cc,alt,cap):
    return f'<!-- wp:image {{"id":{i},"width":"{w}px","height":"auto","sizeSlug":"{size}","linkDestination":"custom"}} -->\n<figure class="wp-block-image size-{size} is-resized"><a href="https://www.inaturalist.org/observations/{obs}" target="_blank" rel="noopener"><img src="{s.src(i)}" alt="{alt}" class="wp-image-{i}" style="width:{w}px;height:auto"/></a><figcaption class="wp-element-caption">{cap}<br>© {ext("https://www.inaturalist.org/people/"+who,who)} / {cc} (iNaturalist)</figcaption></figure>\n<!-- /wp:image -->'
def HTML(c,reps):
    M='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
    c=re.sub(r'<title>(\d+)月 (最高|最低) (-?\d+)℃</title>',lambda m:f"<title>{M[int(m[1])-1]} {'max' if m[2]=='最高' else 'min'} {m[3]}°C</title>",c)
    for a,b in reps:
        assert a in c,a; c=c.replace(a,b)
    c=re.sub(r'(\d)℃',r'\1°C',c)
    left=set(re.findall(r'[\u3000-\u30ff\u4e00-\u9fff\uff00-\uffef℃]+',c)); assert not left,left
    return '<!-- wp:html -->\n'+c+'\n<!-- /wp:html -->'
b=s.b; i=b.index("<div class='eqh'>"); k=b.index('</script>',b.index("getElementById('eqh-map')"))+9
i2=b.index("<div class='eqh'>",k); k2=b.index('</p></div>',b.index('月別の最高気温・最低気温の平均',i2))+10
O='subsp. <em>obesa</em>'; Y='subsp. <em>symmetrica</em>'
RAIN=HTML(b[i:k],[
('オベサの2亜種の記録地点の地図','Map of the recorded localities of the two subspecies of Euphorbia obesa'),
('点をクリックすると記録の詳細が出ます。＋／−で拡大・縮小。記録：GBIF（プレトリア国立植物標本館の標本。自生地を守るため、位置は約10km単位に丸めた）と iNaturalist（研究用グレード。位置は約20km四方の範囲でぼかされている）、2026年12月取得。地図：OpenFreeMap（© OpenMapTiles、© OpenStreetMap contributors）。',
 'Click a point to see details of the record. Use +/− to zoom. Records: GBIF (specimens in the National Herbarium, Pretoria; positions rounded to about 10 km to protect the habitat) and iNaturalist (research grade; positions are obscured within an area about 20 km square), retrieved December 2026. Map: OpenFreeMap (© OpenMapTiles, © OpenStreetMap contributors).'),
('年308mm・67%が10〜3月','308 mm a year, 67% of it in October–March'),('年306mm・60%が10〜3月','306 mm a year, 60% of it in October–March'),
('月別降水量（mm）。濃い棒が10〜3月（南半球の夏）。WorldClim 2.1（1970〜2000年の平年値、約18km格子、Fick &amp; Hijmans 2017）を記録地点で読み取って平均。',
 'Monthly rainfall (mm). Dark bars mark October–March, summer in the Southern Hemisphere. Averages of the values at the recorded localities, from WorldClim 2.1 (1970–2000 normals, grid of about 18 km; Fick &amp; Hijmans 2017).'),
('標本4点（プレトリア国立植物標本館）。位置は約10km単位','Four specimens (National Herbarium, Pretoria). Position rounded to about 10 km'),
('標本（プレトリア国立植物標本館、R.A. Dyer 採集）。位置は約10km単位','Specimen (National Herbarium, Pretoria; collected by R.A. Dyer). Position rounded to about 10 km'),
('標本（プレトリア国立植物標本館）。位置は約10km単位','Specimen (National Herbarium, Pretoria). Position rounded to about 10 km'),
('観察記録。位置はぼかしあり','Observation, with its position obscured'),
('地図を読み込めませんでした。','The map could not be loaded.'),
('地図を拡大・縮小するには Ctrl キーを押しながらスクロールしてください','Use Ctrl + scroll to zoom the map'),('地図を拡大・縮小するには ⌘ キーを押しながらスクロールしてください','Use ⌘ + scroll to zoom the map'),('地図を動かすには2本の指で操作してください','Use two fingers to move the map')])
TEMP=HTML(b[i2:k2],[
('月別の最高気温・最低気温の平均（℃）。点に触れると値が出ます。出典は上の降水量と同じ WorldClim 2.1。月平均の値なので、実際の冷え込みはこれより厳しくなります。',
 'Average monthly maximum and minimum temperatures (°C). Touch a point to see its value. The source is WorldClim 2.1, as for the rainfall above. These are monthly averages, so the actual cold can be more severe.'),
('月別の最高・最低気温','Average monthly maximum and minimum temperatures'),('数値の表','Table of values'),
('<th>最高</th>','<th>Max (°C)</th>'),('<th>最低</th>','<th>Min (°C)</th>'),('>最高</text>','>Max</text>'),('>最低</text>','>Min</text>')])
B=[
P('<em>Euphorbia obesa</em> <small>Hook.f.</small><br>Origin: South Africa (Cape provinces)'),
P('<em>Euphorbia obesa</em> is one of the most popular succulents in Japan, and a star among euphorbias. It is so popular here that there are shops that specialise in it, and enthusiasts who grow nothing else.<br>The specific epithet comes from the Latin <em>obesus</em> (fat, plump), and refers to the round, squat shape of the plant.'),
P('It is found around Kendrew in the Eastern Cape, at elevations of 300–900 m. On flat ground it grows under low shrubs, and on hills in stony soil. Young plants in particular grow sheltered by shrubs, grasses or stones.'),
H('Description'),
P('A small, spineless species with separate male and female plants. It consists of a single, erect, swollen stem, which is hemispherical in young plants and gradually becomes cylindrical with age. It grows up to 20 cm tall and 10 cm in diameter, although plants 25 cm in diameter have also been reported. There are usually 7–10 angles (ridges running lengthwise), which bear small tubercles. The surface is smooth and grey-green to brownish, with horizontal bands of purple.<br>The inflorescences are borne mostly near the top of the stem, with a single peduncle (flower stalk) in the axil of each tubercle. A peduncle may bear more than one cyathium (a cluster of tiny flowers that looks like a single flower): one to five on male plants, and one to three on female plants. The flowers are usually scentless, but are said to give off a faint, fruity fragrance from time to time. I have tried several times, but could not detect it.'),
INAT(393,'large',595,'10791798','andrew_hankey',ext('https://creativecommons.org/licenses/by-sa/4.0/','CC BY-SA 4.0'),'Euphorbia obesa in its habitat','<em>Euphorbia obesa</em>'),
H(O+' and '+Y),
P('In 1939, R.A. Dyer found plants resembling <em>E. obesa</em> at Willowmore, more than 100 km from Kendrew, and in 1941 White, Dyer and Sloane described them as a new species, <em>E. symmetrica</em>. In 1998, Gordon Rowley judged the differences to be small and changed its rank to <em>E. obesa</em> subsp. <em>symmetrica</em>.'),
P('The two are very similar, and there is considerable confusion about how they differ, in Japan and elsewhere. The main differences are as follows.'),
OL(['In <span class="marker-under-blue">mature plants</span> of '+Y+', three to five peduncles arise from the axil of each tubercle, while in '+O+' there is usually only one.',
'In '+O+', several cyathia may develop on each peduncle, while in '+Y+' each peduncle bears a single cyathium.']),
P('Subsp. <em>symmetrica</em> is also sometimes said to be recognisable by its flattened shape, its rounded angles without sharp edges, and its well-developed taproot, like a burdock root. However, '+Y+' is now known to vary in the shape of its body, angles and roots, so it is probably difficult to tell the two apart by these features.'),
P('Some also say that very young seedlings of '+Y+' are lime green. Seedlings like this essentially never appear in '+O+', so this may be a useful clue.'),
P('One caution is that the two subspecies have been confused, very possibly for many years. They also hybridise easily, so the possibility that a plant is a hybrid cannot be ruled out. Any identification depends first of all on a fully reliable source and on information about the locality.'),
P('I have also heard that natural hybrids exist in the area between Kendrew and Willowmore, but as far as I could find out, there is no such information or record.<br>Similar as they are, the two are still treated as subspecies of <em>E. obesa</em>. This is probably because the taxonomic differences between them are recognised, and because they are far enough apart geographically that they do not hybridise in the wild.'),
INAT(398,'full',631,'11270388','audissou',ext('https://creativecommons.org/licenses/by-nc/4.0/','CC BY-NC 4.0'),'Euphorbia obesa subsp. symmetrica in its habitat','<em>Euphorbia obesa</em> subsp. <em>symmetrica</em>'),
H('Climate of the habitat'),
P('I looked at the recorded localities on a map and in climate data. Subsp. <em>obesa</em> grows around Kendrew, south of Graaff-Reinet. Subsp. <em>symmetrica</em> grows about 130 km southwest of there, to the northwest of Willowmore. Both areas are on the southern edge of the Karoo, the semi-arid interior of South Africa.'),
RAIN,TEMP,
P('Annual rainfall is about 300 mm in both areas, and most of it falls in summer, from October to March. Average maximum temperatures in summer are 30–33°C, and average minimum temperatures in winter are 3–4°C. These are monthly averages, so the actual cold can be more severe. The habitat of '+Y+' is about 2°C cooler in summer than that of '+O+', and gets slightly more rain in winter.'),
H('Wild plants'),
P('<em>Euphorbia obesa</em> seems to have been a very rare plant for a long time. Because of its rarity it was traded at high prices, and as a result it was over-collected in the wild. By 1931, the South African government had already banned the export of living plants. A staggering number of plants are said to have been dug up since the species was discovered, but as methods of cultivation became established, this pressure seems to have eased.'),
P('A recent survey put the number of mature plants at fewer than 500, although many young plants are apparently found near Kendrew.'),
P('The species is easy to propagate and widely available, so there is no need for wild plants. Even so, in 2024 plants were traded as wild ones in online auctions in Japan. The reason is probably that so many enthusiasts in Japan want wild plants.'),
H('Cultivation'),
P('Annual rainfall in the habitat is about 300 mm.<br>The average maximum temperature in summer is over 30°C, and in winter the temperature apparently sometimes falls below freezing. Well-rooted plants are quite tolerant of cold, and mine have come through winter under the eaves of my house, enduring temperatures below freezing many times. In Tokyo, it should be possible to overwinter them on a balcony with some care. They tolerate light frost, but it is of course safer to keep frost off them.'),
P('A mix rich in organic matter tends to cause root rot, so I find that a mix based on akadama, pumice and Kanuma soil makes the plants easier to look after.'),
P('From late April (in Japan), cover the plants with shade netting of about 30% to prevent sunburn and heat damage in summer. If the position is too dark, the plants become etiolated and lose their distinctive shape, which is difficult to restore, so take care.<br>The roots are fibrous and thin, and the species can be surprisingly delicate to grow.'),
H('Related articles'),
UL([ja('/zukan/euphorbia-meloformis/','<em>Euphorbia meloformis</em>')+' (in Japanese): distinguished from <em>E. valida</em> by how the peduncles persist',
ja('/zukan/meleuphorbia/','Commonly grown species of series <em>Meleuphorbia</em>')+' (in Japanese): an overview of the group that includes <em>E. obesa</em> and <em>E. meloformis</em>',
ja('/blog/euphorbia-flowers/','The flowers of <em>Euphorbia</em>')+' (in Japanese): the structure of the cyathium, and pollination by hand',
ja('/blog/wild-collected-plants/','On wild-collected plants')+' (in Japanese): poaching in South Africa and the trade in wild plants']),
H('References'),
UL(['Pritchard, D. &amp; Pritchard, A. (2008). <em>Euphorbia World</em> 4(3): 20–23.',
'Bruyns, P.V. (2022). <em>Euphorbia in Southern Africa</em>. pp. 140–147.',
'White, A., Dyer, R.A. &amp; Sloane, B.L. (1941). <em>The Succulent Euphorbieae (Southern Africa)</em>. pp. 549–564.',
ext('https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:347540-1','Plants of the World Online (Kew): <em>Euphorbia obesa</em> Hook.f.')+' (retrieved 28 March 2025)',
'Nihon Taniku Shokubutsu no Kai, a Japanese succulent society (2022). '+ext('https://j-succulent.jp/blog/story/3199/','“Euphorbia symmetrica 02”')+' (in Japanese)',
WC]),
]
META=dict(ja=391,ja_slug='euphorbia-obesa-subsp-obesa',category='field-guide',title='Euphorbia obesa subsp. obesa',slug='euphorbia-obesa-subsp-obesa-en',desc='Euphorbia obesa is a round, spineless species from the Eastern Cape, South Africa. This page covers the origin of its name, how it differs from subsp. symmetrica, the climate of its habitat, the problem of wild plants, and cultivation.')
