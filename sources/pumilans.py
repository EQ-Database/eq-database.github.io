from lib import *
s=Src('pumilans')
C='<em>Euphorbia cuneata</em>'; G=C+' var. <em>pumilans</em>'; c='<em>E. cuneata</em>'
A='Euphorbia cuneata var. pumilans'
def X(i,alt,cap): return s.PIC(i,alt,G+' (cultivated plant)<br>'+cap)
B=[
P(G+' <small>S.Carter</small><br>Origin: Kenya, Tanzania'),
s.WPIC(586,'Herbarium specimen of '+A,G,385,size='full'),
P(C+' grows over a wide area, and is a species of highly variable form. This page focuses on one of its varieties, <em>pumilans</em>, but also introduces the type subspecies and the other subspecies.<br><br>'+c+' is a woody, much-branched shrub that can reach 4 m in height. Bark that peels like paper is one of its beautiful features.<br>The species was described by Vahl in 1791, from a specimen in Forsskål’s Arabian collection.<br><span class="fz-14px">Note: for Forsskål’s expedition to Arabia, see “'+ja('/zukan/euphorbia-fruticosa/','<em>Euphorbia fruticosa</em>')+'” (in Japanese).</span><br><br>In 1911, in the account of <em>Euphorbia</em> in the <em>Flora of Tropical Africa</em>, N.E. Brown recognised how variable the northern forms were, and united them all as synonyms of '+c+'. Brown continued, however, to treat the southern <em>E. spinescens</em> and <em>E. lyciopsis</em> as separate species (both are now included in subsp. <em>spinescens</em>).<br>Now that specimens are available from more areas, it is possible to see the whole picture, and '+c+' is known to be a highly variable species.'),
H('Characteristics and distribution of the subspecies and variety'),
TABLE(['','Characteristics','Distribution'],[
['subsp. <em>cuneata</em>','Up to 4 m tall. Leaves up to 4.5 cm long, wedge-shaped to spatulate. Inflorescences of 4–5 cyathia (clusters of tiny flowers that each look like a single flower), each cyathium 5 mm or more in diameter.','Benin, Chad, Djibouti, Egypt, Eritrea, Guinea, Kenya, Mozambique, Nigeria, Oman, Saudi Arabia, Somalia, Sudan, South Sudan, Tanzania, Togo, Yemen'],
['subsp. <em>wajirensis</em>','Up to 2 m tall. Inflorescences of up to 30 crowded cyathia, each about 3 mm in diameter.','Around Wajir, north-eastern Kenya'],
['subsp. <em>lamproderma</em>','Up to 3 m tall. Bark yellow on the trunk, glossy and purplish on the branches, and peeling readily. Glands tubular, often curving outwards when mature. Styles 3 mm long, united for about the lower two-thirds.','Turkana County and the north-eastern highlands, Kenya'],
['subsp. <em>spinescens</em>','Up to 2 m tall. Bark pale grey to greyish brown, not glossy. Branches spine-tipped. Mature leaves up to 2.5 cm long. Cyathia solitary, or sometimes with two lateral cyathia, one on each side.','North-eastern Tanzania, south-eastern Kenya'],
['subsp. <em>cretacea</em>','Up to 1 m tall.','Nugaal region, Somalia'],
['var. <em>pumilans</em>','Up to 1 m tall. Bark pale grey to greyish brown, not glossy. Branches spreading horizontally, spine-tipped. Mature leaves 1.5–2.0 cm long. Cyathia always solitary.','Highlands of the Moshi–Arusha area, northern Tanzania; near Tsavo, south-eastern Kenya']]),
'<!-- wp:paragraph {"className":"is-style-border-radius-s-convex has-border"} -->\n<p class="is-style-border-radius-s-convex has-border">'+G+'</p>\n<!-- /wp:paragraph -->',
P('Up to 1 m tall, it is the smallest of the subspecies and varieties.<br>Its spiny branches are another of its features. It differs from subsp. <em>spinescens</em> in height, leaf length and cyathia, and these help in identifying it.'),
COLS(X(577,'Narrow leaves of '+A+' clustered at a node','The leaves vary in shape too. They are 1.5–2.0 cm long')+'\n\n'+X(579,'Trunk of '+A+' with peeling, light brown bark','The trunk is not glossy. This one has light-coloured bark'),
X(581,'Branches of '+A+' with small leaves and yellow-green cyathia','The branches take on a spine-like form, one of the features of this variety')+'\n\n'+COLS(X(580,'Dark greyish-brown trunk of '+A+' with peeling bark','A greyish-brown trunk, not glossy.'))),
COLS(X(589,'A single yellow-green cyathium of '+A,'The cyathia are always solitary, one of the features of <em>pumilans</em>'),
X(591,'A young fruit of '+A+', green with a reddish-purple top and fine hairs','The fruit is covered with fine hairs. The upper third is reddish purple.')),
COLS(X(592,'Bare-root seedlings of '+A+' laid out in a tray, showing their swollen roots','Seedlings, about 7–8 months after sowing'),''),
H('Related articles'),
UL([ja('/zukan/euphorbia-fruticosa/','<em>Euphorbia fruticosa</em>')+' (in Japanese): a species from the Arabian Peninsula described by Forsskål']),
H('References'),
UL(['Susan Carter. (1980). <em>Euphorbia cuneata in East and Northeast Tropical Africa</em>.',
'Royal Botanic Gardens, Kew. (n.d.). '+G+' S.Carter. Plants of the World Online. Retrieved May 14, 2025, from '+ext('https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:880545-1','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:880545-1')]),
]
META=dict(ja=556,ja_slug='euphorbia-cuneata-var-pumilans',category='field-guide',title='Euphorbia cuneata var. pumilans',slug='euphorbia-cuneata-var-pumilans-en',desc='Euphorbia cuneata is a widespread and highly variable species. Focusing on var. pumilans, this page covers the features and distribution of each subspecies and variety, and a history that begins with a specimen collected by Forsskål.')
