from lib import *
s=Src('cumulata'); POPUP(s)
N='<em>Euphorbia cumulata</em>'
B=[
P(N+' <small>R.A.Dyer</small><br>Origin: South Africa (Cape provinces)'),
P('<em>E. cumulata</em> was discovered by R.A. Dyer in 1926 and described in 1931.<br>The epithet <em>cumulata</em> refers to its habit, with many stems crowded together on a shared root system.<br>The type locality is Botha’s Ridge, northeast of Grahamstown. The species is known only from a small area of dry country north of the town: specimens have been collected in and around the Great Fish River Nature Reserve to the northeast, and near Carlisle Bridge to the northwest.<br>Its range is not large, but temperature and rainfall vary within it, and there seem to be small differences in form from place to place.'),
s.WPIC(89,'Euphorbia cumulata J&amp;R63 in a pot, with new stems rising around the main stem',N+' J&amp;R63 (cultivated plant)',338,'full'),
P('The plant grows 8–30 cm tall (mostly up to 20 cm) and about 20–100 cm across.<br>At first glance it is not a very distinctive species, and looks much like <em>E. mammillaris</em> or <em>E. heptagona</em>. Its most distinctive feature is that it forms clumps by means of underground stems (rhizomes). This habit is quite different from that of related species, and I find it fascinating.<br>It normally multiplies by rhizomes and does not branch, but in cultivation it often does branch if given plenty of fertiliser.'),
s.WPIC(359,'Euphorbia cumulata J&amp;R56 out of its pot, with branches halfway up the stem',N+' J&amp;R56 (cultivated plant)<br>With plenty of fertiliser this plant has branched halfway up the stem, but the species normally multiplies by rhizomes.',489),
P('It is easy to grow, but rarely offered for sale in Japan. Seed once appeared on a seed dealer’s list, but unfortunately the seedlings turned out to be another species (<em>E. canariensis</em>?).<br>The plants in the photographs are spreading by rhizomes and beginning to form clumps.<br>I now have both male and female plants, and manage to raise a few seedlings every year. If you ever come across this species, I hope you will grow it and observe its features for yourself.'),
H('Climate of the habitat'),
P('I looked at the recorded localities on a map and in climate data. Four specimens have coordinates. All are from around Carlisle Bridge and Grahamstown, and each is recorded as the centre of a square about 25 km across.'),
s.CHART([
('クムラタの記録地点の地図','Map of the recorded localities of Euphorbia cumulata'),
('標本（4件・3地点、いずれも位置が粗い）','Specimens (4, at 3 points, all with approximate positions)'),('位置の範囲（約25km四方）','Possible area (about 25 km square)'),
('点をクリックすると記録の詳細が出ます。＋／−で拡大・縮小。記録：GBIF（標本）、2026年12月取得。緯度経度のある4件を載せています（同じ標本の重複、中国の別の植物の記録、ラベルの地名（Andries Vosloo Kudu 保護区）と座標が約75km離れた標本1点は除外）。地図：OpenFreeMap'+OFM,
 CLICK+'Records: GBIF (specimens), retrieved December 2026. The map shows the four records with coordinates. Duplicates of the same specimen, records of a different plant in China, and one specimen whose coordinates are about 75 km from the place on its label (Andries Vosloo Kudu Reserve) are left out. '+AREA),
('月別降水量・記録のある区画','Monthly rainfall, squares with records'),('年592mm・35%が4〜9月','592 mm a year, 35% of it in April–September'),
('月別の最高・最低気温・記録のある区画',TT+'squares with records'),('最高 28℃（1月）／最低 7℃（7月）','Highest maximum 28°C (January), lowest minimum 7°C (July)'),
('濃い棒は4〜9月（南半球の冬）。気温は月平均の最高・最低で、点に触れると値が出ます。WorldClim 2.1（1970〜2000年の平年値、約4.5km格子、Fick &amp; Hijmans 2017）を、区画（約25km四方）ごとに平均し、3区画の値をさらに平均しました。区画ごとの年間降水量は約530〜670mmです。月平均の値なので、実際の冷え込みはこれより厳しくなります。',
 'Dark bars mark April–September, winter in the Southern Hemisphere. '+TIP+'Values from '+WCT+' were averaged within each square (about 25 km across), and the three squares were then averaged. Annual rainfall in the individual squares is about 530–670 mm. '+COLD),
]),
P('Annual rainfall is about 590 mm (about 530–670 mm depending on the square). Rain falls all year round, with somewhat more in summer, from October to March, and less in winter, from May to July. In summer the average maximum is about 28°C, and in July, in winter, the average minimum is about 7°C.'),
H('Related articles'),
UL([ja('/zukan/meleuphorbia/','Commonly grown species of series <em>Meleuphorbia</em>')+' (in Japanese): an overview of the group that includes <em>E. obesa</em> and <em>E. meloformis</em>',
ja('/zukan/euphorbia-meloformis/','<em>Euphorbia meloformis</em>')+' (in Japanese): told apart from “valida” by how the peduncles (flower stalks) persist']),
H('References'),
UL([WDS+'583–585.',BRU+'113–116.',POWO('Euphorbia cumulata','R.A.Dyer','February 7, 2025','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:346175-1')]),
]
META=dict(drop=[82],ja=80,ja_slug='euphorbia-cumulata',category='field-guide',title='Euphorbia cumulata',slug='euphorbia-cumulata-en',desc='Euphorbia cumulata comes from a small dry area near Grahamstown, South Africa, and is remarkable for forming clumps by underground stems. This page covers its discovery, its form, plants in cultivation, and the climate of its habitat.')
