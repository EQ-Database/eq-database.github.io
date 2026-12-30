from lib import *
s=Src('louwii')
N='<em>Euphorbia louwii</em>'
F=lambda x:x.replace('size-large','size-full').replace('"sizeSlug":"large"','"sizeSlug":"full"')
B=[
P(N+' <small>L.C.Leach</small><br>Origin: South Africa (Limpopo)'),
P('The ending “-ii” on a personal name in a scientific name is a Latin genitive, and shows that the species is named after that person.<br><em>E. louwii</em> is named after Louw, who visited the type locality with L.C. Leach on 1 November 1975. The species was described from a specimen collected on that occasion.'),
H('Distribution and habitat'),
P('It is known only from the northern end of the Waterberg range, around Marken in the former Transvaal, and its range is small. Overgrazing and conversion to farmland have degraded the habitat in the surrounding area, but this species grows in extremely rocky places, and seems to be protected from these effects.<br>It lives among large rocks, and is apparently found together with various deciduous trees, aloes, kalanchoes and other plants.'),
COLS(F(s.INAT(493,91270080,'miamomberg',NC,'Euphorbia louwii in flower in habitat, among rocks beside an aloe',N,note='Growing among rocks with an aloe')),
 F(s.INAT(494,91270080,'miamomberg',NC,'Flowering branches of Euphorbia louwii in habitat',N))),
H('Description'),
P('The cyathia (clusters of tiny flowers that each look like a single flower) are bisexual. The plant grows 0.15–1 m tall and 0.15–0.5 (1) m across.<br>The branches are erect, with 5–7 angles (raised ridges), and green with a blue-grey tinge. Many of them grow from the stem close to the ground, and the stem itself cannot be told apart from the branches. The leaves are needle-like and soon fall.<br>Each spine-shield (the horny pad that joins the bases of neighbouring spines) turns from reddish brown to dark brown. It bears two slender main spines, two stipular spines (stipules that have turned into spines) and, near the base, one more solitary small spine about 1 mm long, making five in all. Spine-shields can be an important character for identifying and classifying species.<br>It is considered close to <em>E. aeruginosa</em> and <em>E. schinzii</em>, but can be recognised by its 5–7-angled branches and five spines, among other features. Five spines are sometimes seen in <em>E. aeruginosa</em> too, but <em>E. louwii</em> differs in having pale streaks between the angles.'),
H('Climate of the habitat'),
P('I looked at the recorded localities on a map and in climate data. To protect the plants, exact localities are not shown; the map shades the squares of about 25 km that contain records.'),
s.CHART([
('ロウウィーの自生地のおおよその範囲の地図','Map of the approximate range of Euphorbia louwii'),('記録のある区画（7）','Squares with records (7)'),
('密猟から自生地を守るため、地点は示さず、記録のある約25km四方の区画を塗るだけにしています。iNaturalist の観察（7件）は保護のため位置がぼかされて公開されており、ぼかしの範囲（0.2°四方）に重なる区画を塗っています。標本は7点（同じ採集の重複を含む）。記録：GBIF、2026年12月取得（栽培株と、ラベルが「WATERBERG」だけで位置が定まらない標本は除外）。＋／−で拡大・縮小。地図：OpenFreeMap'+OFM,
 'To protect the habitat from poaching, localities are not shown; only the squares of about 25 km that contain records are shaded. The iNaturalist observations (7) are published with their positions obscured to protect the plants, and every square that overlaps the obscured area (0.2° square) is shaded. There are seven specimens (including duplicates of the same collection). Records: GBIF, retrieved December 2026 (cultivated plants, and specimens labelled only “WATERBERG”, whose position cannot be determined, are left out). Use +/− to zoom. '+AREA),
('月別降水量・記録のある区画','Monthly rainfall, squares with records'),('年546mm・12%が4〜9月','546 mm a year, 12% of it in April–September'),
('月別の最高・最低気温・記録のある区画',TT+'squares with records'),('最高 30℃（1月）／最低 3℃（7月）','Highest maximum 30°C (January), lowest minimum 3°C (July)'),
('濃い棒は4〜9月（南半球の冬）。気温は月平均の最高・最低で、点に触れると値が出ます。WorldClim 2.1（1970〜2000年の平年値、約4.5km格子、Fick &amp; Hijmans 2017）を、塗った区画のうち記録の範囲（iNaturalist のぼかしの範囲と、標本のある区画）に入る陸上の格子（157）で読み取り、平均しました。雨は11〜3月の夏に集中し、6〜8月はほとんど降りません。区画ごとに見ると、7月の月平均の最低気温は南西の区画で約2℃、北の Marken 付近の区画で約4.5℃です。月平均の値なので、実際の冷え込みはこれより厳しくなります。',
 'Dark bars mark April–September, winter in the Southern Hemisphere. '+TIP+'Values are averages of the 157 land grid cells that lie in the shaded squares and within the range of the records (the obscured areas of the iNaturalist observations, and the squares with specimens), from '+WCT+'. Rain is concentrated in summer, from November to March, and there is almost none from June to August. By square, the average minimum in July is about 2°C in the southwest and about 4.5°C near Marken in the north. '+COLD),
]),
P('Annual rainfall is about 550 mm (about 480–670 mm depending on the place). It is concentrated in summer, from November to March, and there is almost none from June to August. In summer the average maximum is about 30°C, and in July, in winter, the average minimum falls to about 3°C (about 4.5°C in the squares near Marken).'),
H('Cultivation'),
P('It is easy to grow, and ideal for beginners.<br>In its habitat the average minimum in July, the coldest month, is about 3°C. It is also fairly tolerant of cold, and can overwinter as long as it is kept away from frost. Even so, I think it is safer to keep it at 5°C or above.<br>If you follow the basic rule of watering in the growing season only after the pot has dried out completely, it will hardly ever die.<br>Its beautiful bluish branches make it well worth growing for its looks alone.'),
COLS(s.PIC(503,'Euphorbia louwii in a pot, with many erect branches',N+' (cultivated plant)<br>It sends up countless erect branches.<br>Compared with plants in habitat it is rather drawn out all over, and there is much room for improvement in how I grow it. That trial and error is part of the fun.'),
 s.PIC(504,'Close-up of the branches of Euphorbia louwii, with pale streaks between the angles',N+' (cultivated plant)<br>There are pale cream streaks between the angles.<br>Five spines: two main spines, two stipular spines, and one solitary spine at the base')),
H('Related articles'),
UL([ja('/blog/reading-names-and-labels/','How to read names and labels')+' (in Japanese): the abbreviations and symbols used with scientific names']),
H('References'),
UL([BRU+'739–743.','Möller, A. &amp; Becker, R. (2019). <em>Field Guide to the Succulent Euphorbias of southern Africa</em>. p. 80.',POWO('Euphorbia louwii','L.C.Leach','April 11, 2025','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:347188-1')]),
]
META=dict(ja=490,ja_slug='euphorbia-louwii',category='field-guide',title='Euphorbia louwii',slug='euphorbia-louwii-en',desc='Euphorbia louwii is a spiny species known only from the northern end of the Waterberg range in northern South Africa. This page covers its name, distribution and habitat, its five spines and other features, and cultivation.')
