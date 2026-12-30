from lib import *
s=Src('fusca'); POPUP(s)
N='<em>Euphorbia fusca</em>'; SA=('https://creativecommons.org/licenses/by-nc-sa/4.0/','CC BY-NC-SA 4.0')
E='east (Britstown to Kimberley)'; W='west (Namaqualand to southern Namibia)'
f,c,b,h,i=['<em>E. %s</em>'%x for x in('fusca','crassipes','baliola','hopetownensis','inornata')]
rows=[['']+[f,c,b,h,i],
['Glands and flowers','Glands dark brown, rectangular and wider than long.<br>Involucre fairly shallow. Many short, needle-like processes on the outer margin.<br>Peduncles (flower stalks) fall off.','Glands green.<br>Involucre deeper than in '+f+'.','Glands brown to dark brown.<br>Stalks of the male flowers longer than in '+c+', with longer hairs.','Glands pink to purple.<br>Five tooth-like processes.<br>Very short peduncles, 5–7 mm.','Glands olive green above and reddish below.<br>White hairs on the involucre. Fewer needle-like processes on the glands than in '+f+'. Hairs on the flower stalks clearly woolly.'],
['Stem and branches','No branches at the top.<br>Main stem almost spherical.','No branches at the top.<br>Stem cylindrical and branches thicker, compared with '+f+'.','Branches cover the whole top.<br>Branches slender.','Branches fairly thick.<br>Main stem almost spherical.','Largely agrees with '+c+'.'],
['Notes','Marloth’s original description did not mention the glands.','Many populations of '+c+' include both plants whose peduncles fall off and plants whose peduncles do not.','Plants near the place where the type specimen was collected had almost the same form as '+c+'.','Described from a small plant 4.5 cm wide. The small figure and the features described agree with those of '+c+'.','Its relationship to '+f+' and '+h+' has long been pointed out.']]
TAB='<!-- wp:html -->\n<figure class="wp-block-table" style="overflow-x:auto"><table style="min-width:900px;font-size:14px"><tbody>'+''.join('<tr>'+''.join(f'<td{" style=%sbackground-color:#D7D3CC%s"%(chr(34),chr(34)) if k==0 else ""}>{x}</td>' for x in r)+'</tr>' for k,r in enumerate(rows))+'</tbody></table></figure>\n<!-- /wp:html -->'
B=[
P(N+' <small>Marloth</small><br>Origin: Namibia, South Africa (Cape provinces)'),
P(N+' is one of the large medusoid species (medusoid: with snake-like branches radiating from a central stem).<br>The name <em>fusca</em> comes from its distinctive dark brown glands.'),
P('In cultivation it can be told apart to some extent, so I present it here as '+f+', but taxonomically it is now treated as a synonym of '+c+'.<br>And not only '+f+': '+b+', '+h+', '+i+' and others are now synonyms of '+c+' too.'),
P('Perhaps this is because Bruyns is a “lumper”, who gives more weight to ecological continuity than to differences in form.<br>Since each of them does differ in form, I think growers may as well keep them separate.'),
COLS(s.INAT(848,190314086,'dhoare',SA,'Euphorbia crassipes in habitat at Britstown','<em>Euphorbia crassipes</em>',note='Photographed at Britstown, the type locality of '+f),
 s.INAT(849,190314086,'dhoare',SA,'Close-up of the branchless top of Euphorbia crassipes','<em>Euphorbia crassipes</em>')),
P('The main stem is large, up to 20 cm, and some populations (in the Hopetown district) apparently reach 30 cm. It is almost spherical, and bears many crowded branches over almost all of the part above ground, except at the very top, which has none.<br>The table below shows how the species now treated as synonyms differ in form.'),
TAB,
P('I wrote that all of these are now synonyms of '+c+', but naturally many people disagree.<br>In an article in <em>Euphorbia World</em>, Marx criticised Bruyns’s paper for a lack of detailed knowledge.<br>Marx considers '+c+' to be close to <em>E. decepta</em>, and holds that <em>E. decepta</em> should be treated as a variety of '+c+'.<br>Personally, that view feels more convincing to me. What do you think?'),
H('Climate of the habitat'),
P('I looked at the recorded localities on a map and in climate data. In line with the current classification, the map brings together specimens and observations recorded under '+c+' and its synonyms (<em>fusca</em>, <em>baliola</em>, <em>inornata</em> and others), with the colour of each point showing the name on the label. Most records are from inland Northern Cape, from Britstown and Prieska to Griekwastad and Kimberley, at altitudes of about 900–1400 m. There are also a few specimens, under <em>fusca</em> and other names, from Namaqualand and southern Namibia in the west.'),
s.CHART([
('E. crassipes とそのシノニムの記録地点の地図','Map of the recorded localities of Euphorbia crassipes and its synonyms'),
('<em>crassipes</em> の名前（21件）','Under the name <em>crassipes</em> (21)'),('<em>fusca</em> の名前（7件）','Under the name <em>fusca</em> (7)'),
('その他の旧名（<em>baliola</em>・<em>inornata</em>、2件）','Other former names (<em>baliola</em> and <em>inornata</em>, 2)'),
('白抜きは位置が粗い標本（四角が約25km四方の範囲）','White: specimens with approximate positions (the square shows the area, about 25 km across)'),
('点をクリックすると記録の詳細が出ます。＋／−で拡大・縮小。記録：GBIF（標本）と iNaturalist（研究用グレード）、2026年12月取得。名前は Catalogue of Life で <i>E. crassipes</i> のシノニムとされるもの（<i>fusca</i>・<i>baliola</i>・<i>inornata</i>・<i>hopetownensis</i>・<i>eendornensis</i>）をすべて集め、緯度経度のある30件を載せています（栽培株、メキシコ・南米の同名の別植物、座標がラベルの記述と合わない標本は除外）。古い標本の多くは位置が約25km四方の区画単位でしか記録されていないため、四角で範囲を示しました。地図：OpenFreeMap'+OFM,
 CLICK+'Records: GBIF (specimens) and iNaturalist (research grade), retrieved December 2026. I searched for all the names that the Catalogue of Life treats as synonyms of <i>E. crassipes</i> (<i>fusca</i>, <i>baliola</i>, <i>inornata</i>, <i>hopetownensis</i>, <i>eendornensis</i>), and the map shows the 30 records with coordinates. Cultivated plants, different plants of the same name from Mexico and South America, and specimens whose coordinates do not match the label are left out. For many old specimens the position is recorded only to a square about 25 km across, so the area is shown by a square. '+AREA),
('月別降水量・東側（Britstown〜Kimberley）','Monthly rainfall, '+E),('年325mm・78%が10〜3月','325 mm a year, 78% of it in October–March'),
('月別降水量・西側（ナマクアランド〜ナミビア南部）','Monthly rainfall, '+W),('年150mm・64%が10〜3月','150 mm a year, 64% of it in October–March'),
('月別の最高・最低気温・東側（Britstown〜Kimberley）',TT+E),('最高 33℃（1月）／最低 1℃（7月）','Highest maximum 33°C (January), lowest minimum 1°C (July)'),
('月別の最高・最低気温・西側（ナマクアランド〜ナミビア南部）',TT+W),('最高 33℃（1月）／最低 4℃（7月）','Highest maximum 33°C (January), lowest minimum 4°C (July)'),
('濃い棒は10〜3月（南半球の夏）。気温は月平均の最高・最低で、点に触れると値が出ます。WorldClim 2.1（1970〜2000年の平年値、約4.5km格子、Fick &amp; Hijmans 2017）を、位置の細かい記録はその地点で、粗い標本は区画全体で読み取り、東側21か所・西側5か所をそれぞれ平均しました。西側は標本5点だけで、冬に雨が多い場所（Kliprand など）と夏に多い場所（ナミビア南部など）が混ざっています。月平均の値なので、実際の冷え込みはこれより厳しくなります。',
 'Dark bars mark October–March, summer in the Southern Hemisphere. '+TIP+'Values are from '+WCT+', read at the locality for records with precise positions and over the whole square for specimens with approximate ones, then averaged for the 21 places in the east and the 5 in the west. The west is represented by only five specimens, and mixes places with more rain in winter (such as Kliprand) and places with more in summer (such as southern Namibia). '+COLD),
('東側（Britstown〜Kimberley）','East (Britstown to Kimberley)'),('西側（ナマクアランド〜ナミビア南部）','West (Namaqualand to southern Namibia)'),
]),
P('In the east, annual rainfall is about 330 mm (about 240–460 mm depending on the locality), and about 80% of it falls in summer, from October to March. There is almost no rain in winter. The average minimum in July is about 1°C, and falls below 0°C at some localities. The average maximum in summer is about 33°C. The west is drier still, with about 150 mm a year, and mixes places with more rain in winter and places with more in summer.'),
H('Cultivation'),
P('This is without doubt one of the easier euphorbias to grow.<br>It is very tolerant of cold. In my greenhouse the minimum in winter is about 5°C, and that causes no problems at all. Judging from the climate of its habitat, I think it would come through down to about 0°C without trouble if kept almost dry and away from frost.<br>It seems to be especially fond of a difference in temperature between day and night. When hot nights continue, it is a good idea to find ways to cool the plant, such as misting it after sunset.'),
COLS(s.PIC(853,'Seedling of Euphorbia fusca',f+' seedling (cultivated plant)'),
 s.PIC(854,'Euphorbia fusca from above, with blue-green skin',f+' (cultivated plant)<br>The blue-green skin is distinctive. Activity at the growing point is very easy to see, so it is easy to get the knack of growing it.')),
P('If it is regarded as a difficult species, that is probably because the plants in question were collected from the wild.<br>Many wild-collected plants are sold, and at specimen size, close to the maximum for the species.<br>Even if such plants can be rooted, they are said to be hard to maintain, and to weaken gradually and die. They are a high risk, both ethically and in terms of cultivation.'),
P('According to CITES trade records, large numbers of “artificially propagated” '+f+' seem to have entered Japan from Mozambique.<br>Were these plants really artificially propagated?<br>I find it very hard to believe that hundreds of specimen-sized '+f+' are being grown in Mozambique…'),
H('Related articles'),
UL([ja('/zukan/euphorbia-esculenta/','<em>Euphorbia esculenta</em>')+' (in Japanese): a large medusoid species',
ja('/zukan/euphorbia-decepta-subsp-gamkensis/','<em>Euphorbia decepta</em> subsp. <em>gamkensis</em>')+' (in Japanese): the subspecies of <em>E. decepta</em> that now includes <em>E. brevirama</em>',
ja('/blog/wild-collected-plants/','On wild-collected plants')+' (in Japanese): poaching in South Africa, and the trade in wild plants',
ja('/blog/cites/','CITES and Euphorbia')+' (in Japanese): the appendices, and the procedures for import and for trade within Japan']),
H('References'),
UL([ext('https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:346151-1','Plants of the World Online (Kew): Euphorbia crassipes'),
ext('https://www.checklistbank.org/dataset/3LR/taxon/3CNFH','Catalogue of Life: Euphorbia crassipes')+' (used to check synonyms)',WC]),
]
META=dict(ja=844,ja_slug='euphorbia-fusca',category='field-guide',title='Euphorbia fusca',slug='euphorbia-fusca-en',desc='Euphorbia fusca is a large medusoid species, now treated as a synonym of E. crassipes. This page covers the debate over its classification, how it differs from similar species, the climate of its habitat, and cultivation.')
