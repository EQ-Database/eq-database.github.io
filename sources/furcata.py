from lib import *
s=Src('furcata'); POPUP(s)
N='<em>Euphorbia furcata</em>'
B=[
P(N+' <small>N.E.Br.</small><br>Origin: Kenya, Tanzania'),
P(N+' grows from Kenya to Tanzania. The epithet comes from the Latin <em>furcatus</em> (forked), after the forked spines that characterise the species.'),
s.WPIC(435,'Euphorbia furcata from Maktau, Kenya, in flower, with reddened branches',N+', Maktau, Kenya (cultivated plant)<br>The branches turn red at flowering time.',515),
s.WPIC(456,'Euphorbia furcata WY1130 with green branches',N+' WY1130 (cultivated plant)<br>Southeast of Arusha, Tanzania',517),
H('Distribution and description'),
P('It has a very limited range, from southeastern Kenya to northeastern Tanzania, where it grows in dry, sandy, rocky soil. The altitudes written on specimen labels are mostly 160–1300 m.'),
P('This species is closely related to <em>E. uhligiana</em>. The two are hard to tell apart at first glance, but <em>E. furcata</em> can be recognised by the forked spines that gave it its name. The branches are clearly four-angled, and the forked spines grow from sharply pointed tubercles.<br>It grows by sending out countless branches in all directions. At flowering time the branches turn red, and the plant is at its most beautiful.'),
s.WPIC(434,'Close-up of a branch of Euphorbia furcata, with forked spines on pointed tubercles',N+', Maktau, Kenya (cultivated plant)<br>Forked spines grow from sharply pointed tubercles.',499),
P('The species forms a tuber, and plants grown from cuttings can form one too (although it may be hard to get one as good as that of a seedling).'),
H('Climate of the habitat'),
P('I looked at the recorded localities on a map and in climate data. Most specimens are from southeastern Kenya (Mariakani to Kinango, and Kasigau) and northeastern Tanzania (the South Pare Mountains, and Lake Chala to Taveta). There are also specimens from the Chyulu Hills, and from Olduvai Gorge in Tanzania, far to the west. The map shows the 13 with coordinates.'),
s.CHART([
('フルカタの記録地点の地図','Map of the recorded localities of Euphorbia furcata'),
('記録地点（標本 11件）','Recorded localities (11 specimens)'),('白抜きは位置が粗い標本（2件）','White: specimens with approximate positions (2)'),
('点をクリックすると記録の詳細が出ます。＋／−で拡大・縮小。記録：GBIF（標本）、2026年12月取得。緯度経度のある13件を載せています（同じ標本の重複は除外）。地図：OpenFreeMap'+OFM,
 CLICK+'Records: GBIF (specimens), retrieved December 2026. The map shows the 13 records with coordinates (duplicates of the same specimen are left out). '+AREA),
('月別降水量・記録のある地点','Monthly rainfall, recorded localities'),('年757mm・67%が3〜5月と11〜12月','757 mm a year, 67% of it in March–May and November–December'),
('月別の最高・最低気温・記録のある地点',TT+'recorded localities'),('最高 31℃（2月）／最低 15℃（7月）','Highest maximum 31°C (February), lowest minimum 15°C (July)'),
('濃い棒は雨季（3〜5月と11〜12月）。気温は月平均の最高・最低で、点に触れると値が出ます。WorldClim 2.1（1970〜2000年の平年値、約4.5km格子、Fick &amp; Hijmans 2017）を、位置の細かい標本はその地点で、位置が粗い標本は約10km四方の平均で読み取り、同じ格子に重なる記録を1地点として11地点の値を平均しました。記録地点ごとに見ると、年間降水量は約490〜1080mm、格子の標高は約150〜1460mと幅があります。西に離れた Olduvai 渓谷の標本1点は、ほかより乾いた場所です。',
 'Dark bars mark the rainy seasons (March–May and November–December). '+TIP+'Values are from '+WCT+', read at the locality for specimens with precise positions and averaged over a square about 10 km across for those with approximate ones. Records in the same grid cell count as one locality, and the values of the 11 localities were averaged. The individual localities vary, with annual rainfall of about 490–1080 mm and grid-cell altitudes of about 150–1460 m. The one specimen from Olduvai Gorge, far to the west, is from a drier place than the rest.'),
]),
P('Annual rainfall averages about 760 mm (about 490–1080 mm depending on the locality) and falls in two rainy seasons, March to May and November to December. It is warm all year round. The average maximum is 25–31°C, and the average minimum is about 15°C even in July and August, the coolest months.'),
H('Cultivation'),
P('It is easy to grow, and one of the best species to start with if you are interested in the euphorbias of Kenya.'),
P('It is less tolerant of cold than South African species, so take care on that point. From my own experience, I think it is best kept above about 7–8°C.<br>If a plant is damaged by cold, cuttings root easily, so you might like to try growing a tuber from a cutting.'),
P('The tuber stores water, so I recommend leaving longer intervals between waterings the larger the plant is.'),
s.WPIC(436,'Euphorbia furcata from Maktau, Kenya, out of its pot, showing the tuber and roots',N+', Maktau, Kenya (cultivated plant)<br>A tuberous species. Branches that touch the ground form tubers too.',544),
s.WPIC(457,'Euphorbia furcata from Taru, Kenya, with reddish brown branches',N+', Taru, Kenya (cultivated plant)',546),
H('Related articles'),
UL([ja('/blog/provenance-and-field-numbers/','Provenance and field numbers')+' (in Japanese): how to read field numbers and provenance',
ja('/blog/propagation-cuttings/','Propagation by cuttings')+' (in Japanese): how and when to take cuttings']),
H('References'),
UL(['Carter, S. (1989). <em>The Euphorbia Journal</em> 6. pp. 94–95.',POWO('Euphorbia furcata','N.E.Br','April 2, 2025','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:346575-1/images')]),
]
META=dict(ja=432,ja_slug='euphorbia-furcata',category='field-guide',title='Euphorbia furcata',slug='euphorbia-furcata-en',desc='Euphorbia furcata grows from Kenya to Tanzania and is named after its forked spines. This page covers its form, the climate of its habitat, and how to grow it, including tubers from cuttings and its tolerance of cold.')
