from lib import *
s=Src('gamkensis')
K='subsp. <em>gamkensis</em>'; D='subsp. <em>decepta</em>'; F='<em>Euphorbia decepta</em> subsp. <em>gamkensis</em>'
POWO='https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:77305711-1'
B=[
P(F+' <small>(Marx) Bruyns</small><br>Origin: South Africa (Cape provinces)'),
P('This is one of the medusoid euphorbias, familiar in Japan simply as “gamkensis”. Many now think that it should be merged with <em>E. decepta</em>, and POWO treats it as a subspecies of that species.'),
P('Plants with the field number GM225 are from the type locality. They were collected by Marx at “South Africa, Cape, ≤10km SE of Calitzdorp along Gamka-east road, ±400m”.'),
P('The name <em>gamkensis</em> means that the plant grows around Gamka. The Latin ending <em>-ensis</em> means “of, or from, a place”.'),
P('The specific epithet <em>decepta</em> comes from the Latin <em>deceptus</em> (deceived). My guess is that it refers to the many euphorbias that look like this species and are hard to tell from it.<br>There are certainly many medusoid euphorbias similar to <em>E. decepta</em>, and the following have now been merged with it.'),
UL(['<em>E. albertensis</em>','<em>E. suppressa</em>','<em>E. brevirama</em>','<em>E. astrophora</em>','<em>E. brevirama</em> var. <em>supraterra</em>']),
H('Distribution and habitat'),
P('It grows in a small area of the Klein Karoo, from Calitzdorp to Oudtshoorn, and is apparently one of the rarer euphorbias in habitat.<br>The area has a large difference in temperature between day and night, especially in winter. The Swartberg mountains separate it from the populations of the Great Karoo (the typical subspecies of <em>E. decepta</em>).'),
P('Calitzdorp is well known for its port wine, and Oudtshoorn for its ostrich industry, so much so that it is called the “ostrich capital of the world”. Development for these industries is said to be threatening the habitat. With such a small range, this euphorbia is especially vulnerable to such effects.'),
P('Note: the Klein Karoo is the same as the Little Karoo. <em>Klein</em> is Afrikaans for “small”.'),
s.INAT(423,10903286,'vfrith',NC,'Euphorbia decepta in habitat, with short branches radiating from a central stem','<em>Euphorbia decepta</em>',590),
H('Description'),
P('In mature plants the stem is 50–90 mm (up to 150 mm) thick. The branches radiate and point upwards, and are 15–60 mm (up to 80 mm) long and 4–10 mm thick. Dead peduncles (flower stalks) may remain on the plant, but gradually wear away.'),
P('It is not clearly distinct from <em>E. decepta</em>, and is said to differ only slightly in its flowers.<br>The easiest difference to see is in the style. In '+K+' it is about 2 mm long and divided to about the middle, whereas in '+D+' the fused part at the base is long and only the tip is shallowly divided.'),
P('The margins of the glands are very shallowly notched. I have never seen tooth-like processes on the glands of '+K+', but very small ones are apparently found on some plants.'),
P('My personal impression is that '+K+' is smaller overall and tends to keep its spherical shape as it grows, whereas '+D+' more often becomes cylindrical with age.<br>The capsules also seem to differ: they are hairy in '+K+' and hairless in '+D+'.'),
s.WPIC(429,'Euphorbia decepta subsp. gamkensis with yellow flowers and green capsules at the branch tips',F+' (cultivated plant)<br>It is hard to see in the photograph, but the capsules are sparsely hairy.',421),
H('Cultivation'),
P('Many medusoid euphorbias are difficult, but this one has few quirks and is among the easier ones to grow.<br>It also flowers well in cultivation, and is one of the easier ones to propagate. In Japan I think it most often begins to flower in May or June. Watering after a dry period can also trigger flowering.'),
P('It is fairly hardy, and a minimum temperature of 5°C or more is unlikely to cause any trouble.<br>As long as it is kept free of frost, it should even withstand 0°C (provided, without exception, that the plant is healthy).<br>However, cold tolerance varies a good deal with how and where a plant is grown, so watch the condition of your plant.'),
P('Compared with other medusoid euphorbias, it has short branches (15–60 mm). If it is watered too often or gets too little sun, the branches grow long and etiolated, so their length is a guide to how you are growing it.'),
P('The plant can store a lot of water in its spherical body, so alternate clearly between wet and dry.<br>It is also important to give it good ventilation and keep the air from stagnating.'),
COLS(s.PIC(426,'A young potted Euphorbia decepta subsp. gamkensis with short, thick branches',F+' (cultivated plant)<br>Calitzdorp, RSA'),s.PIC(427,'A potted Euphorbia decepta subsp. gamkensis with many short branches around a thick stem',F+' (cultivated plant)<br>The length of the branches is one guide to how you are growing it.')),
H('Related articles'),
UL([ja('/zukan/euphorbia-brevirama/','<em>Euphorbia brevirama</em>?')+' (in Japanese): what the plants sold as “brevirama” really are',
ja('/zukan/euphorbia-fusca/','<em>Euphorbia fusca</em>')+' (in Japanese): a large medusoid species',
ja('/blog/provenance-and-field-numbers/','Provenance and field numbers')+' (in Japanese): how to read field numbers and provenance']),
H('References'),
UL(['Bruyns, P.V. (2022). <em>Euphorbia in Southern Africa</em>. pp. 297–299.','Möller, A. &amp; Becker, R. (2019). <em>Field Guide to the Succulent Euphorbias of southern Africa</em>. pp. 150–151.',
'White, A., Dyer, R.A. &amp; Sloane, B.L. (1941). <em>The Succulent Euphorbieae (Southern Africa)</em>. pp. 431–432.',
'Royal Botanic Gardens, Kew. (n.d.). '+F+' (Marx) Bruyns. Plants of the World Online. Retrieved March 30, 2025, from '+ext(POWO,POWO)]),
]
META=dict(ja=413,ja_slug='euphorbia-decepta-subsp-gamkensis',category='field-guide',title='Euphorbia decepta subsp. gamkensis',slug='euphorbia-decepta-subsp-gamkensis-en',desc='Euphorbia decepta subsp. gamkensis is a small medusoid euphorbia from the Klein Karoo, South Africa. This page covers its name, the type locality plants numbered GM225, how it differs from subsp. decepta, its habitat, and cultivation.')
