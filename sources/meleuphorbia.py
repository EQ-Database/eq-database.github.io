from lib import *
s=Src('meleuphorbia')
def INAT(i,alt,sp,obs,who,note,size='large',mod=''):
    o=f'https://www.inaturalist.org/observations/{obs}'
    return f'<!-- wp:image {{"id":{i},"sizeSlug":"{size}","linkDestination":"custom"}} -->\n<figure class="wp-block-image size-{size}"><a href="{o}" target="_blank" rel="noopener"><img src="{s.src(i)}" alt="{alt}" class="wp-image-{i}"/></a><figcaption class="wp-element-caption"><em>{sp}</em><br>© {ext("https://www.inaturalist.org/people/"+who,who)} / {ext("https://creativecommons.org/licenses/by-nc/4.0/","CC BY-NC 4.0")} (iNaturalist{mod})<br>{note}</figcaption></figure>\n<!-- /wp:image -->'
E=lambda x:f'<em>Euphorbia {x}</em>'
B=[
P('<strong>Genus <em>Euphorbia</em>, subgenus <em>Athymalus</em>, section <em>Anthacanthae</em>, series <em>Meleuphorbia</em></strong><br>These names are successive ranks in the classification. The series contains the following 14 species, many of them vigorous plants that are well known in cultivation.'),
OL([E(x) for x in 'susannae pseudoglobosa tubiglans obesa meloformis polygona cumulata pulvinata ferox mammillaris heptagona stellispina pentagona pillansii'.split()]),
H('Form and distribution'),
P('The euphorbias of series <em>Meleuphorbia</em> are found in South Africa, Lesotho and Eswatini (formerly Swaziland), but most are concentrated in the south and southeast of South Africa. The exception is <em>E. pulvinata</em>, the only one with a wide range.<br>They vary greatly in form, from shrubs up to 2 m tall, such as <em>E. polygona</em>, to species that sit sunken in the ground, such as <em>E. susannae</em>, and spherical ones, such as <em>E. obesa</em>.'),
COLS(s.PIC(895,'Two potted plants: Euphorbia polygona var. nivea in front, and Euphorbia polygona var. polygona J&amp;R86 behind','Front: <em>Euphorbia polygona</em> var. <em>nivea</em><br>Back: <em>Euphorbia polygona</em> var. <em>polygona</em> J&amp;R86 Parson’s Vlei, Port Elizabeth'),
 s.PIC(898,'Euphorbia polygona var. ambigua J&amp;R162 Burbank, west of Klipplaat, RSA','<em>Euphorbia polygona</em> var. <em>ambigua</em> J&amp;R162 Burbank, west of Klipplaat, RSA')),
COLS(s.PIC(891,'Euphorbia nesemannii sp.nova.aff. PV1491 Montagu, RSA, now treated as a synonym of Euphorbia pseudoglobosa','<em>Euphorbia nesemannii</em> sp.nova.aff. PV1491 Montagu, RSA<br>Now treated as a synonym of <em>Euphorbia pseudoglobosa</em>.'),
 s.PIC(897,'Euphorbia cumulata J&amp;R63 East of Ecca Pass Monument, a species that spreads by underground stems','<em>Euphorbia cumulata</em> J&amp;R63 East of Ecca Pass Monument<br>It spreads by underground stems, a feature not seen in the other species of series <em>Meleuphorbia</em>.')),
H('The <em>E. heptagona</em> complex'),
P('It has been proposed that the following species be treated together as the <em>E. heptagona</em> complex.'),
UL(['<em>E. heptagona</em> (including <em>E. enopla</em> and <em>E. atrispina</em>)','<em>E. mammillaris</em> (including <em>E. fimbriata</em>)','<em>E. aggregata</em>','<em>E. ferox</em>','<em>E. pulvinata</em>']),
P('<em>E. aggregata</em> is not among the 14 species listed above, but Kew’s Plants of the World Online (POWO) treats it as a separate species.<br>A “species complex” is a group whose members may look different, but whose boundaries are blurred and continuous, so that it is difficult to divide them clearly into species.<br>Such a group is an interesting one to study, because it lets you see the uncertainties of classification, and the process of divergence itself. By growing plants with locality data and comparing them, you can get a sense of this continuity and diversity.<br>The photographs below are from iNaturalist. They compare <em>E. ferox</em> from the southern and northern limits of its range, and show how much the species varies.'),
COLS(INAT(907,'Euphorbia ferox from Vanwyksdorp, the southernmost record','Euphorbia ferox','103800063','danielkamen','The form that grows at Vanwyksdorp, the southernmost locality on iNaturalist.'),
 INAT(908,'Another photograph of Euphorbia ferox from Vanwyksdorp','Euphorbia ferox','103800063','danielkamen','The Vanwyksdorp form. It differs from the well-known form.')),
INAT(911,'Euphorbia ferox from Steynsburg, the northernmost record','Euphorbia ferox','146881498','ugor','The form from Steynsburg, the northernmost locality on iNaturalist.'),
COLS(s.PIC(900,'Euphorbia ferox J&amp;R164 Farm ‘Drie Kuilen’ east of Steytlerville','<em>Euphorbia ferox</em> J&amp;R164 Farm ‘Drie Kuilen’ east of Steytlerville'),
 s.PIC(901,'Euphorbia ferox Swanepoelspoort, between Willowmore and Klipplaat','<em>Euphorbia ferox</em> Swanepoelspoort, between Willowmore and Klipplaat')),
COLS(s.PIC(902,'Euphorbia heptagona J&amp;R54 North of Triumpheeter’s Drift, Eastern Cape','<em>Euphorbia heptagona</em> J&amp;R54<br>North of Triumpheeter’s Drift, Eastern Cape.<br>The place name is given as on the label. It may refer to Trompetter’s Drift.'),
 s.PIC(903,'Euphorbia aggregata sp. aff. J&amp;R116 Valley of Desolation, North/West of Graaff Reinet','<em>Euphorbia aggregata</em> sp. aff. J&amp;R116 Valley of Desolation, North/West of Graaff Reinet.')),
H('A shared feature: sticky seeds'),
P('The seeds of the euphorbias in series <em>Meleuphorbia</em> are all slightly sticky.<br>This may not be a coincidence, but an ecological strategy.'),
UL(['Sticking to the bodies of animals','Being carried short distances by rainwater','Sticking to the soil, which secures the conditions for germination']),
P('These features probably allow the plants to replace themselves efficiently from one generation to the next in a harsh, semi-arid environment.'),
H('Taking a fresh look at common species'),
P('All 14 species are tough and easy to grow and propagate, so they have long been widely grown as plants for beginners.<br>With the recent popularity of euphorbias, however, the term “common species” has taken on a somewhat negative ring, and there is a growing tendency to avoid them.'),
P('This may be because novelty and rarity are what win approval on social media, and it is hard to stand out from others with common species.<br>But growing common species brings the pleasure of engaging with the plant itself, and not with other people.'),
P('To observe a plant’s form and growth, and come to understand it deeply, without regard to its price or rarity: there is nothing showy about this, but it is the very essence of growing plants.'),
COLS(INAT(918,'Euphorbia pulvinata from the northern limit of its range','Euphorbia pulvinata','246317897','norberthahn','A form of <em>E. pulvinata</em> that looks completely different from the familiar one. It grows at the northern limit of the range.'),
 INAT(2952,'Euphorbia pulvinata from near the southern limit of its range','Euphorbia pulvinata','13201893','jamiepote','A form that grows near the southern limit of the range. The species has an extremely wide range and varies greatly.','full','; cropped at the bottom')),
COLS(INAT(920,'Euphorbia pillansii in its habitat','Euphorbia pillansii','188134277','kobus_lubbe','<em>E. pillansii</em> has been gaining popularity recently.'),
 INAT(921,'Euphorbia pillansii with red new spines','Euphorbia pillansii','147331614','kobus_lubbe','A beautiful form whose new spines are flushed with red.')),
COLS(INAT(922,'Euphorbia heptagona in its habitat','Euphorbia heptagona','242248183','abdullateefismail','A superb form, but difficult to identify.'),
 INAT(923,'Euphorbia heptagona, a form that may correspond to E. enopla','Euphorbia heptagona','232574907','andre_vm15','Is this the form known as <em>E. enopla</em>?')),
H('Related articles'),
UL([ja('/zukan/euphorbia-meloformis/',E('meloformis'))+' (in Japanese): distinguished from <em>E. valida</em> by how the peduncles (flower stalks) persist',
ja('/zukan/euphorbia-obesa-subsp-obesa/',E('obesa'))+' (in Japanese): the best-known species of series <em>Meleuphorbia</em>',
ja('/zukan/euphorbia-cumulata/',E('cumulata'))+' (in Japanese): a species of series <em>Meleuphorbia</em> that forms clumps by underground stems',
ja('/blog/overlooked-common-species/','Overlooked common species')+' (in Japanese): why it is worth growing common species',
ja('/blog/genus-euphorbia/','The genus <em>Euphorbia</em>')+' (in Japanese): its classification and an overview']),
]
META=dict(ja=882,ja_slug='meleuphorbia',category='field-guide',title='Commonly grown species of series Meleuphorbia',slug='meleuphorbia-en',desc='An introduction to the 14 euphorbias of series Meleuphorbia, including E. obesa and E. meloformis: their form and distribution, the E. heptagona complex, their sticky seeds, and why common species deserve a fresh look.')
