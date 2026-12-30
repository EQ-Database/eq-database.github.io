from lib import *
s=Src('carter866')
def T(head,rows,cap):
    th='<thead><tr>'+''.join(f'<th>{x}</th>' for x in head)+'</tr></thead>' if head else ''
    return '<!-- wp:table {"hasFixedLayout":false} -->\n<figure class="wp-block-table"><table>'+th+'<tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in rows)+f'</tbody></table><figcaption class="wp-element-caption">{cap}</figcaption></figure>\n<!-- /wp:table -->'
def PRE(t): return f'<!-- wp:preformatted -->\n<pre class="wp-block-preformatted">{t}</pre>\n<!-- /wp:preformatted -->'
G='https://www.gbif.org/occurrence/912045464'
prov=ja('/blog/provenance-and-field-numbers/','Provenance and field numbers')
L='<em>E. leontopoda</em>'
B=[
H('There is a number, but nothing comes up'),
P('In my greenhouse there is a young plant of <em>Euphorbia leontopoda</em>, a species from Somalia. Its label carries the number “Carter 866”. As I wrote in “'+prov+'” (in Japanese), a number like this combines the name of the collector with a collection number. As long as I had the number, I should have been able to trace where the plant came from.'),
P('But however much I searched, nothing came up. A search for “leontopoda Carter 866” found only a few listings of young plants for sale, and I could not tell where or when it had been collected.'),
P('This article is a record of how I traced that number through specimen databases. I describe not only the result but also how I searched. I hope it will help others who have a plant with a number but no idea what the number refers to.'),
s.PIC(1436,'Euphorbia leontopoda (Carter 866) seen from above, with long paired spines and yellowish-green flower buds along the edges of the angles','<em>Euphorbia leontopoda</em>, Carter 866'),
H('Who is “Carter”?'),
P('The first clue is the name. When it comes to the euphorbias of Somalia, the first Carter to come to mind is Susan Carter of the Royal Botanic Gardens, Kew. Carter studied the Euphorbiaceae of East Africa and Somalia for many years, and also wrote the account of the family in the <em>Flora of Somalia</em>. It was this same Carter who described '+L+' as a new species in 1992.'),
P('In other words, “Carter 866” is very likely to be a collection number of the author of the species. If so, the specimen should be at Kew.'),
H('Searching a specimen database'),
P('Specimen records from botanic gardens and museums around the world are brought together in a database called GBIF (the Global Biodiversity Information Facility). Many of the specimens at Kew can be searched there too.'),
P('In GBIF you can narrow down specimens not only by scientific name but also by collector (Recorded by) and collection number (Record number). I searched with the following conditions.'),
UL(['Collector: Carter, S.','Collection number: 866','Country: Somalia']),
P('Just one record was found.'),
T(None,[['Collector and number','Carter, S. 866'],['Date collected','11 February 1981'],['Country','Somalia'],['Held at','Royal Botanic Gardens, Kew (spirit collection, 45638.000)'],['Identification','<strong>Euphorbia L.</strong> (to genus only)'],['Locality','Not given']],'From the '+ext(G,'GBIF record')),
P('Now I understood why it had not turned up before. In the database, this specimen was registered only as “a species of <em>Euphorbia</em>”. A search for the name <em>leontopoda</em> could never have found it.'),
P('Specimens are identified little by little after they are collected. Those collected before a species was described, in particular, are often left identified “to genus” or “unidentified”. When a name finds nothing, the quickest way is to <strong>search by collector and number</strong>.'),
H('The numbers before and after tell you the place'),
P('The remaining question was the locality. The record for number 866 did not give a place.'),
P('This is where the nature of collection numbers helps. Collectors assign numbers in the order in which they collect. So by looking at the numbers before and after, from the same day, you can tell where they were that day.'),
P('I therefore listed all the specimens that Carter collected on 11 February 1981.'),
T(['Number','Plant','Locality'],[['862','<em>Aloe jucunda</em>','Mirsa Plateau, below NW facing escarpment'],['863','<em>Euphorbia hararensis</em>','(not given)'],['864','<em>Striga gesnerioides</em>','Gaan Libah Forest Station'],['<strong>866</strong>','<strong>Euphorbia L.</strong>','<strong>(not given)</strong>'],['867','<em>Sansevieria phillipsiae</em>','Mirsa Plateau, below north-facing escarpment of Gaan Libah'],['868–877','<em>Coccinia</em>, <em>Cotyledon barbeyi</em>, <em>Crassula</em> and others','Mirsa Plateau (all the same place)']],'From the records of Kew specimens registered in GBIF'),
P('That day, Carter was in the area of Gaan Libah. Number 862 and numbers 867–877 were collected on the Mirsa Plateau, below the north-facing escarpment of Gaan Libah, and number 864 at Gaan Libah Forest Station, in the forest above the escarpment.'),
P('Number 866, the one in question, falls between 864 (the forest above the escarpment) and 867 (the plateau below it). Collection numbers are not always assigned strictly in the order of the day’s walk. So the number cannot settle whether 866 was collected above the escarpment or below it. All that can be said is “the area of Gaan Libah”.'),
P('The place name that came down with the young plant is “Mirsa Plateau”. Someone probably added this name, which refers to the plateau below the escarpment, at some stage along the way. It does not conflict with the specimen records, but they do not confirm it either. I decided to treat it as just what it is: information that has been handed down.'),
H('What came to light'),
P('Traced in this way, the small plant in my hands turned out to have more of a story behind it than I had imagined.'),
UL(['<strong>Collected by the author of the species</strong>: Carter 866 was collected by Susan Carter, who described '+L+'.',
'<strong>The same area as the type locality</strong>: Gaan Libah is also where the type specimen of '+L+' (Bally B 7162, 1949) was collected.',
'<strong>Eleven years before the description</strong>: the plant was collected in 1981, and the species was described in 1992. During this fieldwork in Somalia, Carter also collected specimens of other species that Carter would later describe, such as <em>E. erigavensis</em> (936) and <em>E. ponderosa</em> (943).']),
P('At the same time, some things remain unknown. The records do not yet confirm that specimen 866 at Kew really is <em>leontopoda</em>. Nor do they show whether it was collected above or below the escarpment. I have also not yet been able to check whether this number is cited in the original description of 1992. What I have found is only that “the number, the date and the area of Gaan Libah fit together without contradiction”.'),
H('Writing the label'),
P('Based on what I found, I decided to write the label like this.'),
PRE('E. leontopoda\nCarter 866, Mirsa Plateau, Somalia'),
P('In my database, I keep a little more detail.'),
PRE('Euphorbia leontopoda S.Carter\nCarter 866 (11 Feb 1981)\nMirsa Plateau, Somalia (place name handed down with the plant)\nNote: in the Kew record, the locality of 866 is blank.\nThe numbers before and after it on the same day are from\nGaan Libah Forest Station (864) and the Mirsa Plateau\nbelow the escarpment (862, 867–877)'),
P('The important part is the note at the end. If you keep what you have found out separate from what you have inferred, the next person to receive the plant can judge for themselves how far to trust it.'),
H('Tips for tracing a number'),
OL(['<strong>Think about who the collector is</strong>: from the abbreviation or surname, think of researchers and collectors who worked in the region. If the name is the same as that of the author of the species, the plant may have been collected by the author in person.',
'<strong>Search by collector and number, not by scientific name</strong>: in a GBIF search, you can use “Recorded by” and “Record number”. Specimens often still carry an old identification, or are identified only to genus.',
'<strong>Look at the numbers before and after from the same day</strong>: even if the locality is blank, they give you an idea of where the collector went that day. If the places before and after differ, however, you cannot decide between them.',
'<strong>Record what you know separately from what you infer</strong>: add a brief note of your evidence to the label or database.']),
P('Because a single number had survived, I was able to trace my way back more than 40 years to one particular day, and to the escarpment of Gaan Libah in Somalia. I hope we will keep the numbers on our labels, and pass them on to the next person.'),
H('Related articles'),
UL([prov+' (in Japanese): how to read field numbers and provenance',
ja('/blog/finding-literature/','How to find literature')+' (in Japanese): original descriptions and monographs, and how to get hold of them',
ja('/zukan/euphorbia-erigavensis/','<em>Euphorbia erigavensis</em>')+' (in Japanese): a Somali species that Carter collected during the same fieldwork']),
H('References'),
UL([ext(G,'GBIF: Carter, S. 866 (Royal Botanic Gardens, Kew, spirit collection 45638.000)'),
ext('https://www.gbif.org/occurrence/search?recorded_by=Carter,%20S.&amp;event_date=1981-02-11','GBIF: specimens collected by Carter, S. on 11 February 1981'),
'Carter, S. (1992). New pair-spined species of <em>Euphorbia</em> (Euphorbiaceae) from Somalia. <em>Nordic Journal of Botany</em> 12(4): 403–421.']),
]
META=dict(ja=1424,ja_slug='carter-866',category='articles',title='Tracing “Carter 866”',slug='carter-866-en',desc='The label of my Euphorbia leontopoda carries the number “Carter 866”, but searching for it found nothing. This is the record of how I used specimen databases to trace it back to a day in Somalia in 1981.')
