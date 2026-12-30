from lib import *
s=Src('capsaintemariensis')
G='<em>Euphorbia cap-saintemariensis</em>'
def IN(i,obs,who,w,alt,note=''):
    return s.INAT(i,obs,who,NC,alt,G,w,note).replace('size-large','size-full').replace('"sizeSlug":"large"','"sizeSlug":"full"')
B=[
P(G+' <small>Rauh</small><br>Origin: Madagascar'),
P('This is a rare euphorbia known only from Tanjona Vohimena, at the southernmost tip of Madagascar.<br>It was described by Werner Rauh in 1970.<br>The epithet comes from Cap Sainte Marie, the former name of Tanjona Vohimena.'),
COLS(IN(472,7230607,'mamy_andriamahay',339,'Euphorbia cap-saintemariensis in habitat, its branches spreading along the ground','In habitat, the branches creep along the ground.'),
IN(473,66239821,'esrakotoarisoa',335,'Euphorbia cap-saintemariensis in habitat')),
H('Habitat and present status'),
P('It lives in a very small area (0.877806 km²) of a windswept limestone plateau.<br>Because its habitat is so extremely limited, the risk of extinction is considered high, and it is classed as Critically Endangered (CR) on the Red List of the IUCN (International Union for Conservation of Nature). This category is for species in the most critical condition. The next category after it is Extinct in the Wild (EW), which shows just how serious the situation of this species is.'),
H('Climate of the habitat'),
P('I looked at the recorded habitat on a map and in climate data. To protect the plants, localities are not shown, and I have shaded the squares of about 25 km that contain records.'),
s.CHART([
('カプサンテマリエンシスの自生地のおおよその範囲の地図','Map of the approximate range of Euphorbia cap-saintemariensis'),
('記録のある区画（3）','Squares with records (3)'),
('密猟から自生地を守るため、地点は示さず、記録のある約25km四方の区画を塗るだけにしています。iNaturalist の観察（9件）は保護のため位置がぼかされて公開されており、ぼかしの範囲（0.2°四方）に重なる区画を塗っています。標本は12点（同じ採集の重複と、<i>E. decaryi</i> var. <i>cap-saintemariensis</i> の名前のものを含む）。記録：GBIF、2026年12月取得（植物園の栽培株と、Cap Sainte Marie から約130km離れた Ambovombe〜Fort-Dauphin 間の標本1点は除外）。＋／−で拡大・縮小。地図：OpenFreeMap（© OpenMapTiles、© OpenStreetMap contributors）。',
 'To protect the habitat from poaching, localities are not shown; only the squares of about 25 km that contain records are shaded. The iNaturalist observations (9) are published with their positions obscured to protect the plants, and every square that overlaps the obscured area (0.2° square) is shaded. There are 12 specimens (including duplicates of the same collection, and specimens under the name <i>E. decaryi</i> var. <i>cap-saintemariensis</i>). Records: GBIF, retrieved December 2026 (plants cultivated in botanic gardens, and one specimen from between Ambovombe and Fort-Dauphin, about 130 km from Cap Sainte Marie, are left out). Use +/− to zoom. '+AREA),
('月別降水量・記録のある区画','Monthly rainfall, squares with records'),('月別の最高・最低気温・記録のある区画','Average monthly maximum and minimum temperatures, squares with records'),
('年433mm・24%が4〜9月','433 mm a year, 24% of it in April–September'),('最高 32℃（1月）／最低 13℃（7月）','Highest maximum 32°C (January), lowest minimum 13°C (July)'),
('濃い棒は4〜9月（南半球の冬）。気温は月平均の最高・最低で、点に触れると値が出ます。WorldClim 2.1（1970〜2000年の平年値、約4.5km格子、Fick &amp; Hijmans 2017）を、塗った区画のうち記録の範囲（iNaturalist のぼかしの範囲と、標本のある区画）に入る陸上の格子（32）で読み取り、平均しました。雨は12〜2月に多く、5〜6月にも少し降ります。',
 'Dark bars mark April–September, winter in the Southern Hemisphere. Temperatures are monthly average maximums and minimums; touch a point to see its value. Values are averages of the 32 land grid cells of the shaded squares that fall within the area of the records (the obscured areas of the iNaturalist observations and the squares with specimens), from WorldClim 2.1 (1970–2000 normals, grid of about 4.5 km; Fick &amp; Hijmans 2017). Most rain falls in December–February, with a little in May–June as well.'),
]),
P('Annual rainfall is low, at about 430 mm. Most of it falls from December to February, but there is a little in May and June as well. Temperatures are high throughout the year: the average maximum is 32°C in summer and about 25°C even in July, in winter, and the average minimum in July is about 13°C.'),
H('Cultivation'),
P('It is a rare species, threatened with extinction in the wild, but it has no particular quirks in cultivation, and it is propagated there to a fair extent. It is not often sold, but if you look patiently you should be able to find one.<br><br>Among the species native to Madagascar it is relatively tolerant of cold, and withstands minimum temperatures down to about 5°C.<br>It also tolerates heat well, and is tough enough to take the height of a Japanese summer in its stride.'),
P('In cultivation, however, the branches tend to grow upright, and it takes some ingenuity to bring the plant closer to the creeping form it has in habitat.<br>In a deep pot the tuberous root grows large (lengthwise), but the branches tend to grow upright, perhaps because the plant is not under stress.<br>Good ventilation, so that the air does not stagnate, goes without saying. I think it is also important to put the plant under some stress by letting the wind blow directly on it (use an oscillating fan or something similar, so that the wind is not constant).'),
COLS(s.PIC(465,'A 7–8-year-old seedling of Euphorbia cap-saintemariensis in a pot',G+' (cultivated plant)<br>A 7–8-year-old seedling'),
s.PIC(466,'A 7–8-year-old seedling of Euphorbia cap-saintemariensis with low, spreading branches',G+' (cultivated plant)<br>A 7–8-year-old seedling. This one spreads its branches along the ground, though not as much as plants do in habitat')),
P('It flowers freely, and propagation is easy.<br>The flowers are greyish green to olive green, and another feature of the species is that they stand upright instead of nodding like those of <em>E. decaryi</em> (<em>E. boiteaui</em>) and <em>E. cylindrifolia</em>.<br>With the years, the branches wear and become white and smooth.<br>The leaves have wavy margins and are highly ornamental. Their colour varies with the light, from green to a purplish olive green. In poor light they are green and the margins are less wavy, so they are a useful guide to your growing conditions.'),
COLS(s.PIC(468,'Upright, olive-green flowers of Euphorbia cap-saintemariensis',G+' (cultivated plant)<br>The flowers do not nod. They are a beautiful olive green'),
s.PIC(470,'White, smooth older branches of Euphorbia cap-saintemariensis',G+' (cultivated plant)<br>The branches wear with the years, becoming white and smooth')),
P('Growing from seed is also easy. It is not a fast-growing species, but in about five years you can raise a plant that is worth looking at. It can be brought into flower within six months of sowing, but it takes 2–3 years to reach a size at which you can harvest seed in earnest.<br>It is a species that is fun to grow while your thoughts wander to its habitat.<br>If you ever come across one, do pick it up and try growing it.'),
H('Related articles'),
UL([ja('/zukan/euphorbia-tulearensis/','<em>Euphorbia tulearensis</em>')+' (in Japanese): a species from Madagascar listed in CITES Appendix I',
ja('/blog/cites/','CITES and Euphorbia')+' (in Japanese): the Appendices, and the procedures for import and for trade within Japan']),
H('References'),
UL(['IUCN. 2023. “<em>Euphorbia cap-saintemariensis</em>.” <em>The IUCN Red List of Threatened Species</em>. Accessed April 3, 2025. '+ext('https://www.iucnredlist.org/species/44315/10889657','https://www.iucnredlist.org/species/44315/10889657')+'.']),
]
META=dict(ja=459,ja_slug='euphorbia-cap-saintemariensis',category='field-guide',title='Euphorbia cap-saintemariensis',slug='euphorbia-cap-saintemariensis-en',desc='Euphorbia cap-saintemariensis is a critically endangered species that grows only on a tiny limestone plateau at the southernmost tip of Madagascar. This page covers its habitat and status, and how to grow plants that look as they do in the wild.')
