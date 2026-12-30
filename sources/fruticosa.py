from lib import *
s=Src('fruticosa')
G='<em>Euphorbia fruticosa</em>'; g='<em>E. fruticosa</em>'
F='<em>Flora Aegyptiaco-Arabica</em>'
B=[
P(G+' <small>Forssk.</small><br>Origin: Saudi Arabia, Yemen'),
P('This euphorbia grows in the dry regions of the south-western Arabian Peninsula.<br>It was named by Peter Forsskål, a naturalist born in Finland.<br>The epithet <em>fruticosa</em> is an adjective from Latin, meaning “shrubby” or “bushy”.'),
COLS(s.PIC(566,'Euphorbia fruticosa PH219, a cluster of ribbed stems with dense reddish-brown spines',G+' PH219 (cultivated plant)<br>Wadi Al-Hadud, S/W of Mankhah, Yemen<br>(“Mankhah” is as written on the label. It may be the town of Manakhah.)'),
s.PIC(567,'Euphorbia fruticosa AJB126, a tall, slender stem with yellow flowers near the tip',G+' AJB126 (cultivated plant)<br>South of Nashamak, Yemen<br>This plant is of a different type from ordinary '+g)),
P('In '+F+', written by Forsskål and published by Niebuhr in 1775, after Forsskål’s death, '+g+' is described as follows.<br><br>“Spiny, many-angled, about two inches thick; less than a foot tall.”<br>(Original: aculeata, multangula, crassitie bipollicari; subpedalis.)'),
s.WPIC(574,'The page of Flora Aegyptiaco-Arabica that includes Euphorbia fruticosa',F,415,size='full'),
H('Habitat and form'),
P('It grows in well-drained places in dry deciduous shrubland, such as steep slopes, rock crevices and gravelly soil.<br>'+g+' is highly variable in form, and I find it a very hard species to pin down.<br>Environmental factors such as elevation and the nature of the soil may influence its form.<br>It is sold in Japan, though not in large numbers, and variegated and inermis (spineless) forms can also be seen.'),
s.WPIC(564,'Euphorbia fruticosa FN755, a cluster of pale green, ribbed stems with short spines',G+' FN755 (cultivated plant)<br>20km N of Ma’bar, Yemen',314),
H('Cultivation'),
P('It is easy to grow. It also tolerates drought well, and does not suffer even if it is kept almost dry in winter.<br>In winter, there is generally no problem as long as you can keep it at around 5°C (I think it would probably survive even about 0°C if it is not exposed to frost).<br>It produces one branch after another from the sides, so it is easy to propagate from offsets.<br>Self-pollination is not difficult either, but seedlings are hardly ever sold, perhaps because offsets are so much simpler.'),
H('Forsskål, the author of the name'),
COLS(s.PIC(569,'Portrait of Peter Forsskål, the naturalist who described Euphorbia fruticosa','Peter Forsskål',size='full'),
s.PIC(570,'Title page of Flora Aegyptiaco-Arabica, 1775',F+', published by Niebuhr in 1775, after Forsskål’s death',size='full')),
P('Forsskål was a naturalist and botanist born in Finland, which was then part of the Kingdom of Sweden, and was a student of Carl Linnaeus, who is known as the father of modern taxonomy.<br>Forsskål was a member of the Royal Danish Arabia Expedition (1761–1767), a national project planned by order of '+ext('https://en.wikipedia.org/wiki/Frederick_V_of_Denmark','King Frederick V of Denmark')+'.<br>To Europeans of the time, the Arabian Peninsula was almost unexplored. But since ancient times South Arabia (now Yemen) had been known as “Arabia Felix”, a mysterious land rich in incense and spices, and this seems to have been part of the background to the project.<br>Forsskål collected many plants in Egypt, Yemen and elsewhere, described a large number of new species, and also recorded many insects, fishes and mammals. The plant specimens are still kept in Copenhagen. '+g+' is one of the plants found on this expedition.<br>Malaria spread during the journey, and Forsskål died in 1763, aged only 31.<br>The only member to return home was '+ext('https://en.wikipedia.org/wiki/Carsten_Niebuhr','Niebuhr, a mathematician, geographer and explorer')+', so it is not hard to imagine how gruelling the expedition was.<br>Forsskål died young, but in that short life made great contributions to botany and zoology.'),
H('Related articles'),
UL([ja('/zukan/euphorbia-cuneata-var-pumilans/','<em>Euphorbia cuneata</em> var. <em>pumilans</em>')+' (in Japanese): a variety of <em>E. cuneata</em>, a species described from Forsskål’s specimens',
ja('/zukan/euphorbia-erigavensis/','<em>Euphorbia erigavensis</em>')+' (in Japanese): a spiny species from northern Somalia']),
H('References'),
UL(['Forsskål, Peter. (1775). '+F+'. p. 94.',
'Royal Botanic Gardens, Kew. (n.d.). '+G+' Forssk. Plants of the World Online. Retrieved May 9, 2025, from '+ext('https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:346570-1','https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:346570-1')]),
]
META=dict(ja=550,ja_slug='euphorbia-fruticosa',category='field-guide',title='Euphorbia fruticosa',slug='euphorbia-fruticosa-en',desc='Euphorbia fruticosa grows in the dry regions of the south-western Arabian Peninsula and was named by Peter Forsskål. This page covers the original description, the habitat and variable form of the species, its easy cultivation, and the story of its author.')
