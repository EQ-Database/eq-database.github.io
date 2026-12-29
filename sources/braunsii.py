from lib import *
import re
s=Src('braunsii')
# popup texts of the 150 map records
b=s.b
for a,c in [('（<i>E. rudis</i> の名前で登録）',' (recorded as <i>E. rudis</i>)'),('位置は約25km四方の区画の中心として記録されたもの','Position recorded as the centre of a square about 25 km across'),('位置は所蔵機関が保護のため約10km単位に丸めたもの','Position rounded to about 10 km by the holding institution to protect the plants'),
 ('プレトリア国立植物標本館（PRE）','National Herbarium, Pretoria (PRE)'),('南アフリカ国立植物園標本館（NBG）','Compton Herbarium, Cape Town (NBG)'),('キュー植物園（K）','Royal Botanic Gardens, Kew (K)'),('（所蔵機関の記載なし）','(holding institution not stated)'),('日付なし','no date'),('Kolberg, H.H. ほか 1891','Kolberg, H.H. et al. 1891')]:
    assert a in b,a; b=b.replace(a,c)
b=re.sub(r'iNaturalist の観察（([\d-]+|no date)、([^）]*)）',r'iNaturalist observation (\1, \2)',b)
b=re.sub(r'標本 ([A-Z][^（<]*)（([^）]*)）',r'Specimen \1 (\2)',b)
b=re.sub(r'ラベル「([^」]*)」',r'Label: “\1”',b); s.b2=s.b; s.b=b
def LINKIMG(i,size,href,alt,cap):
    return f'<!-- wp:image {{"id":{i},"sizeSlug":"{size}","linkDestination":"custom"}} -->\n<figure class="wp-block-image size-{size}"><a href="{href}" target="_blank" rel="noopener"><img src="{s.src(i)}" alt="{alt}" class="wp-image-{i}"/></a><figcaption class="wp-element-caption">{cap}</figcaption></figure>\n<!-- /wp:image -->'
C4=ext('http://creativecommons.org/licenses/by/4.0/','CC BY 4.0')
N="north (Orange River basin to southern Namibia)"; W="west (Tankwa Karoo to around Sutherland)"; G="south (Great Karoo)"
T="Average monthly maximum and minimum temperatures, "
B=[
f'<!-- wp:image {{"id":56,"width":"395px","height":"auto","sizeSlug":"full","linkDestination":"none","align":"right"}} -->\n<figure class="wp-block-image alignright size-full is-resized"><img src="{s.src(56)}" alt="Herbarium specimen of Euphorbia braunsii" class="wp-image-56" style="width:395px;height:auto"/><figcaption class="wp-element-caption">Type specimen at Kew (K000253296)<br>© '+ext('http://specimens.kew.org/Herbarium/K000253296','Royal Botanic Gardens, Kew')+' / '+C4+'</figcaption></figure>\n<!-- /wp:image -->',
P('<em>Euphorbia braunsii</em> <small>N.E.Br.</small><br>Origin: South Africa (Cape provinces), Namibia'),
H('Discovery and classification'),
P('<em>E. braunsii</em> was discovered and collected near Aberdeen, South Africa, in 1911 by Brauns, and was sent to Kew in September of that year. The species is named after him.'),
P('N.E. Brown also described <em>E. rudis</em>, from a specimen collected in southern Namibia in 1909.'),
P('For a long time <em>E. rudis</em> and <em>E. braunsii</em> were regarded as separate species. One reason was a mistake in the description of <em>E. braunsii</em> in <em>Flora Capensis</em>. N.E. Brown apparently described it as having an underground main stem with densely crowded branches at the top (something like <em>E. clavarioides</em>, perhaps). This seems to have spread a false picture of the plant and caused confusion.'),
P('White et al. (1941) pointed out that typical plants of the two can be clearly told apart, but that there is no boundary between them, only continuous variation. Compared with <em>E. braunsii</em>, <em>E. rudis</em> was said to have more slender stems and branches, smaller cyathia, and tubercles whose tips tend to curve back slightly near the top of the branch. These features vary widely, however, and there are many intermediates, so <em>E. rudis</em> is now included in <em>E. braunsii</em>.'),
P('The less familiar name <em>E. rangeana</em> is another synonym of <em>E. braunsii</em>. Kurt Dinter gave it to plants he had collected in the Klein Karas mountains of Namibia, but his description was inadequate, and the name became a synonym of <em>E. rudis</em> (and so, today, of <em>E. braunsii</em>). Dinter apparently also called this plant <em>E. marientalii</em>.'),
P('For the abbreviations and symbols used with scientific names, see “'+ja('/blog/reading-names-and-labels/','How to read names and labels')+'” (in Japanese).'),
LINKIMG(62,'large','https://www.inaturalist.org/observations/172638917','Euphorbia braunsii','<em>Euphorbia braunsii</em><br>© '+ext('https://www.inaturalist.org/people/m_d','m_d')+' / '+C4+' (iNaturalist)'),
H('Distribution and habitat'),
P('The species has a wide range, from the Cape provinces of South Africa to Namibia. Most of this is summer-rainfall country, although it apparently also grows in the winter-rainfall region, near Jakkalswater, northeast of Steinkopf.'),
H('Climate of the habitat'),
P('I looked at the recorded localities on a map and in climate data. The map shows 150 iNaturalist observations and specimens that have coordinates, from the Northern Cape, the Western Cape and the western part of the Eastern Cape in South Africa to south-central Namibia.'),
s.CHART([
("ブラウンシーの記録地点の地図","Map of the recorded localities of Euphorbia braunsii"),
("記録地点（iNaturalist 112件・標本 10件）","Recorded localities (112 iNaturalist observations, 10 specimens)"),("白抜きは位置が粗い標本（28件）","White: specimens with approximate positions (28)"),
("点をクリックすると記録の詳細が出ます。＋／−で拡大・縮小。記録：GBIF（標本）と iNaturalist（研究用グレード）、2026年12月取得。緯度経度のある150件を載せています（シノニムの <i>E. rudis</i> などの名前の記録も含む。iNaturalist で位置がぼかされた観察、同じ標本の重複は除外）。地図：OpenFreeMap（© OpenMapTiles、© OpenStreetMap contributors）。",
 "Click a point to see details of the record. Use +/− to zoom. Records: GBIF (specimens) and iNaturalist (research grade), retrieved December 2026. The map shows the 150 records with coordinates, including those under synonyms such as <i>E. rudis</i>. Observations with obscured positions on iNaturalist and duplicates of the same specimen are left out. Map: OpenFreeMap (© OpenMapTiles, © OpenStreetMap contributors)."),
("月別降水量・北部（オレンジ川流域〜ナミビア南部）","Monthly rainfall, "+N),("年192mm・26%が4〜9月","192 mm a year, 26% of it in April–September"),
("月別降水量・西部（タンクワ・カルー〜Sutherland 周辺）","Monthly rainfall, "+W),("年206mm・60%が4〜9月","206 mm a year, 60% of it in April–September"),
("月別降水量・南部（グレート・カルー）","Monthly rainfall, "+G),("年239mm・38%が4〜9月","239 mm a year, 38% of it in April–September"),
("月別の最高・最低気温・北部（オレンジ川流域〜ナミビア南部）",T+N),("最高 34℃（1月）／最低 3℃（7月）","Highest maximum 34°C (January), lowest minimum 3°C (July)"),
("月別の最高・最低気温・西部（タンクワ・カルー〜Sutherland 周辺）",T+W),("最高 31℃（2月）／最低 2℃（7月）","Highest maximum 31°C (February), lowest minimum 2°C (July)"),
("月別の最高・最低気温・南部（グレート・カルー）",T+G),("最高 31℃（1月）／最低 2℃（7月）","Highest maximum 31°C (January), lowest minimum 2°C (July)"),
("濃い棒は4〜9月（南半球の冬）。気温は月平均の最高・最低で、点に触れると値が出ます。WorldClim 2.1（1970〜2000年の平年値、約4.5km格子、Fick &amp; Hijmans 2017）を、位置の細かい記録はその地点で、位置が粗い標本はその区画（約25km四方または約10km四方）の平均で読み取りました。同じ格子に重なる記録は1地点とし、地域ごとに地点の値を平均しています（北部53・西部15・南部34地点）。北部は夏の雨、西部は冬の雨が中心で、南部はその中間で雨が一年に散らばります。北部でも西寄りの Concordia 付近（Springbok の北東）の記録は、4〜9月の雨が半分を超えています。記録地点ごとの年間降水量は約80〜380mmです。月平均の値なので、実際の冷え込みはこれより厳しくなります。",
 "Dark bars mark April–September (the cooler half of the year in the Southern Hemisphere). Temperatures are monthly average maximums and minimums; touch a point to see its value. Values are from WorldClim 2.1 (1970–2000 normals, grid of about 4.5 km; Fick &amp; Hijmans 2017), read at the locality for records with precise positions, and averaged over the square (about 25 km or 10 km across) for specimens with approximate ones. Records in the same grid cell count as one locality, and the values are averaged by region (53 localities in the north, 15 in the west, 34 in the south). The north has mainly summer rain and the west mainly winter rain; the south lies between the two, with rain spread through the year. Even in the north, records from the western side near Concordia (northeast of Springbok) have more than half of their rain in April–September. Annual rainfall at individual localities is about 80–380 mm. Because these are monthly averages, actual cold spells are more severe."),
("北部（オレンジ川流域〜ナミビア南部）","North (Orange River basin to southern Namibia)"),("西部（タンクワ・カルー〜Sutherland 周辺）","West (Tankwa Karoo to around Sutherland)"),("南部（グレート・カルー）","South (Great Karoo)"),
]),
P('Rainfall is low in all three regions, averaging about 190–240 mm a year (about 80–380 mm depending on the locality). The north receives most of its rain in summer, mainly from January to March, while the west, from the Tankwa Karoo to around Sutherland, receives somewhat more in the cooler months, April to September. In summer the average maximum reaches 31–34°C, and in July, in midwinter, the average minimum falls to 2–3°C.'),
H('Cultivation'),
P('There are exceptions, but it seems to me that species with a wide natural range are often adaptable and not very demanding in cultivation. <em>E. braunsii</em> is not a plant for beginners, but it is not hard to grow either.'),
P('To pollinate it, pick a male flower and rub it against the female flower of another plant. The structure of the flowers and how to pollinate them are explained in “'+ja('/blog/euphorbia-flowers/','The flowers of Euphorbia')+'” (in Japanese), with photographs of this species.'),
P('Poached plants, which have become a problem in recent years, are another matter. They have clearly been pulled up and handled roughly. I think many of them grow poorly and are hard to keep alive in the long term. I have written about the background to the illegal trade in “'+ja('/blog/wild-collected-plants/','On wild-collected plants')+'” (in Japanese) and “'+ja('/blog/cites/','CITES and Euphorbia')+'” (in Japanese). I feel that, as enthusiasts, we have a responsibility not to buy plants of such doubtful origin.'),
LINKIMG(67,'full','https://www.inaturalist.org/observations/142230842','Euphorbia braunsii','<em>Euphorbia braunsii</em><br>© '+ext('https://www.inaturalist.org/people/ricusnel','ricusnel')+' / '+C4+' (iNaturalist)'),
H('Related articles'),
UL([ja('/blog/euphorbia-flowers/','The flowers of Euphorbia')+' (in Japanese): how a cyathium is built, and how to pollinate it by hand',
ja('/blog/wild-collected-plants/','On wild-collected plants')+' (in Japanese): poaching in South Africa',
ja('/blog/cites/','CITES and Euphorbia')+' (in Japanese): the procedures for import and for trade within Japan',
ja('/blog/reading-names-and-labels/','How to read names and labels')+' (in Japanese): synonyms, abbreviations and symbols']),
H('References'),
UL(['White, A., Dyer, R.A. &amp; Sloane, B.L. (1941). <em>The Succulent Euphorbieae (Southern Africa)</em>. pp. 468–476.',
'Bruyns, P.V. (2022). <em>Euphorbia in Southern Africa</em>. pp. 258–263.',
'Royal Botanic Gardens, Kew. (n.d.). <em>Euphorbia braunsii</em> N.E.Br. Plants of the World Online. Retrieved January 18, 2025, from '+ext('https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:345843-1','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:345843-1')]),
]
META=dict(ja=48,ja_slug='euphorbia-braunsii',category='field-guide',title='Euphorbia braunsii',slug='euphorbia-braunsii-en',desc='Euphorbia braunsii grows from the Cape provinces of South Africa to Namibia. This page covers how E. rudis came to be included in it, its distribution, the climate of its habitat, and cultivation.')
