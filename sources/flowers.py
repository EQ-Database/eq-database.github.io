from lib import *
s=Src('flowers')
def IM(i,alt,cap=None):
    c=f'<figcaption class="wp-element-caption">{cap}</figcaption>' if cap else ''
    return f'<!-- wp:image {{"id":{i},"sizeSlug":"large","linkDestination":"none"}} -->\n<figure class="wp-block-image size-large"><img src="{s.src(i)}" alt="{alt}" class="wp-image-{i}"/>{c}</figure>\n<!-- /wp:image -->'
def TWO(a,b):
    col=lambda x:f'<!-- wp:column -->\n<div class="wp-block-column">{IM(*x)}</div>\n<!-- /wp:column -->'
    return f'<!-- wp:columns -->\n<div class="wp-block-columns">{col(a)}\n\n{col(b)}</div>\n<!-- /wp:columns -->'
A='Flowers of a Euphorbia'
B=[
P('Most of what we think of as a “euphorbia flower” is not actually a flower. It is a structure called a cyathium, or the bracts that surround one. Understanding this unusual structure is more than a matter of knowledge, because it also bears on cultivation and pollination. And once you look past the first impression to how the flowers are built, euphorbias become even more interesting.'),
H('The cyathium'),
P('The flowers of <em>Euphorbia</em> are very different from flowers in the usual sense. They are borne in a specialised structure called a <strong>cyathium</strong> (plural: cyathia).'),
P('Inside a cup-shaped involucre are one female floret and several male florets, and around the rim there are usually five cyathial glands. The whole looks at first glance like a single flower.'),
P('It is not a simple flower, however. Traditionally, the cyathium has been understood as a false flower: a cluster of female and male florets, each reduced to the extreme. More recently, it has been proposed that the cyathium is not just a cluster of flowers but <strong>a “hybrid” structure, in which a female flower and male partial inflorescences are integrated</strong>. In this view, the cyathium is an evolutionarily unusual structure, with properties somewhere between those of a flower and an inflorescence.'),
TWO((1042,'Close-up of a cyathium of Euphorbia pentops, with the female flower at the centre and male flowers around it','<em>Euphorbia pentops</em><br>The boundary between the pedicel and the male flower is fairly clear. The female flower is at the centre. As the male flowers mature, the female flower gradually loses its ability to be pollinated.'),
    (1030,'Close-up of male flowers of Euphorbia braunsii, with hairy pedicels below them','<em>Euphorbia braunsii</em><br>The hairy part below the male flower is the pedicel. With flowers of this type, pick a male flower with tweezers and rub it against the female flower of another plant.')),
TWO((1031,'Cyathium of Euphorbia globosa with a mature female flower and distinctive glands','<em>Euphorbia globosa</em><br>The female flower matures first. The male flowers then mature and push out from within the lobes. The shape of the glands is distinctive.'),
    (1033,'Cyathium of Euphorbia multiceps, with male and female flowers emerging from a cup','<em>Euphorbia multiceps</em><br>The structure of the cyathium is easy to see here, with the male and female flowers emerging from a cup. The female flower is partly hidden behind the male flowers. A faint boundary is visible on each male flower, and the slightly paler part below it is the pedicel.')),
H('Avoiding self-pollination'),
P('In cultivation, many euphorbias will set seed after self-pollination, but this is rarely observed in the wild. In general, they have mechanisms such as the following, which favour cross-pollination.'),
P('<strong>1. Timing (protogyny)</strong><br>The female flower matures first, and the male flowers release their pollen later. This greatly limits the chance of self-pollination. The medusoid species are typical examples.'),
f'<!-- wp:image {{"id":1045,"width":"339px","height":"auto","aspectRatio":"0.7499874441263623","sizeSlug":"large","linkDestination":"none"}} -->\n<figure class="wp-block-image size-large is-resized"><img src="{s.src(1045)}" alt="Cyathia of Euphorbia pentops in the female phase, before the male flowers emerge" class="wp-image-1045" style="aspect-ratio:0.7499874441263623;width:339px;height:auto"/><figcaption class="wp-element-caption"><em>Euphorbia pentops</em><br>The female flower matures first. At this stage the male flowers are still developing, waiting inside the cyathial lobes.</figcaption></figure>\n<!-- /wp:image -->',
P('<strong>2. Physical distance</strong><br>The relative positions of the female and male flowers change, for example as the pedicel lengthens, which makes self-pollination less likely (<em>E. globosa</em> and others).'),
P('<strong>3. Separate male and female plants (dioecy)</strong><br>In some groups, individual plants are either male or female. The euphorbias of '+ja('/zukan/meleuphorbia/','series <em>Meleuphorbia</em>')+' (in Japanese), such as <em>E. obesa</em>, <em>E. valida</em> and <em>E. polygona</em>, are of this type.'),
P('<strong>4. Synchrony within a group of cyathia (separate flowering phases)</strong><br>A cyathium does not work alone. Several cyathia function together, each at a different time.<br>• Central cyathium: male phase<br>• Lateral cyathia (early): female phase<br>• Lateral cyathia (late): male phase'),
TWO((1036,'A group of cyathia in which the lateral ones are in the female phase','Synchronised flowering: the lateral cyathia in the female phase'),
    (1037,'A group of cyathia in which the central one is in the male phase','The central cyathium in the male phase. The female flowers of the lateral cyathia are not yet mature.')),
H('The shape of the glands'),
P('The glands are a characteristic feature of the cyathium and play an important part in attracting pollinators.'),
P('The plants once separated as the genus <em>Monadenium</em>, now included in <em>Euphorbia</em>, have a large horseshoe-shaped gland, which is thought to have formed by the fusion of what were originally four glands. This change of shape can be seen as an example of evolution in both appearance and function.'),
H('Pollination in cultivation'),
P('In my experience, the stigma can be pollinated for roughly five to seven days. The male flowers are short-lived, so it is important not to miss the time when they are releasing pollen.'),
P('Collect the pollen with tweezers or a brush, and rub it gently onto the stigma of the female flower.'),
P('It seems that pollen can be stored in a refrigerator or freezer if necessary, but I have not found a reliable way of doing this myself.'),
P('For many species, I find that around 11 a.m. is the best time of day to pollinate. Check the condition of the flowers before you start.'),
P('For species with fairly long male flowers or pedicels (in <em>Euphorbia</em>, the part that resembles a filament), pick a male flower with tweezers and rub it against the stigma. For species whose male flowers are hard to pick, such as <em>E. obesa</em> and <em>E. valida</em>, collect the pollen with a brush or cotton swab and rub it gently onto the stigma of another plant. Moistening the brush or swab slightly makes the pollen easier to pick up, but pollen is said to lose its ability to fertilise when wet, so this may not be ideal (although seed does still set).'),
P('A black cotton swab, or a brush with dark bristles, makes it easier to see whether pollen has stuck to it.'),
H('Self-pollination and cross-pollination'),
P('Many euphorbias can be self-pollinated, although there are more empty seeds and germination rates fall. For reliable seed set and genetic diversity, I think it is better to have at least two plants that are different clones.'),
P('With species that are grown by grafting and circulate only as a single clone, self-pollination may be worth a try.'),
H('In closing'),
P('This has turned into a long article. If you have read this far, I hope you now have a good grasp of how euphorbia flowers are built and what their parts are called. The photographs should look different to you from when you started reading.'),
P('As for pollinating by hand, I think trying it yourself matters far more than reading about it.'),
P('What I have written here is based on my experience as a hobbyist, so please do not take it as an academic account. If you notice any mistakes, I would be grateful if you let me know.'),
TWO((1052,A),(1053,A)),
P('The real reason I wrote this article is that work leaves me frustratingly little time for pollinating, and I was secretly hoping that my wife would take over the job. Please!'),
TWO((1055,A),(1056,A)),TWO((1062,A),(1058,A)),
H('Related articles'),
UL([ja('/blog/genus-euphorbia/','The genus <em>Euphorbia</em>')+' (in Japanese): its classification and an overview',
ja('/zukan/euphorbia-braunsii/','<em>Euphorbia braunsii</em>')+' (in Japanese): flowers with long pedicels',
ja('/zukan/euphorbia-globosa/','<em>Euphorbia globosa</em>')+' (in Japanese): the pedicel lengthens and separates the female and male flowers',
ja('/zukan/euphorbia-multiceps-subsp-multiceps/','<em>Euphorbia multiceps</em>')+' (in Japanese): a species that shows the structure of the cyathium clearly',
ja('/zukan/meleuphorbia/','Commonly grown species of series <em>Meleuphorbia</em>')+' (in Japanese): an overview of the group that includes <em>E. obesa</em> and <em>E. meloformis</em>']),
]
META=dict(ja=1018,ja_slug='euphorbia-flowers',category='articles',title='The flowers of Euphorbia',slug='euphorbia-flowers-en',desc='What looks like a euphorbia flower is a structure called a cyathium. This article explains its female and male flowers, how self-pollination is avoided, the shape of the glands, and how to pollinate plants by hand in cultivation.')
