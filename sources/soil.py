from habitat import *
T='''
0|The soil where <em>Euphorbia obesa</em> grows wild is estimated to be slightly alkaline. Looked up on a soil map, the records in the field guide have a pH of about 7.7. Akadama (5.7–6.4) and Kanuma pumice (5.9), two materials widely used for potted plants in Japan, are slightly acidic. After the rocks of <a1>Part 4</a> (in Japanese), this article looks at the soil of the habitats, comparing it with the potting materials used every day.
1|What is pH?
2|pH is a number that shows whether something is acidic or alkaline. 7 is neutral, less than 7 is acidic, and more than 7 is alkaline.
3|A difference of 1 means a tenfold difference in acidity. Soil of pH 6 is ten times as acidic as soil of pH 7.
4|Many plant nutrients are easiest to absorb in soil of pH 6–7. In soil that leans towards alkaline, iron, manganese and some other nutrients tend to run short (Purdue Extension).
5|Are the usual potting materials acidic or alkaline?
6|pH of the soil at the records of species in the field guide, and of potting materials used in Japan
7|← Acidic
8|Neutral
9|Alkaline →
10|Habitat soil
11|E. multiceps
12|E. obesa
13|E. louwii
14|Potting materials
15|Rice husk char
17|Perlite
18|Vermiculite
19|Akadama
21|Kiryu sand
23|Kanuma
24|Peat moss
26|The figures are pH. Bands show the range of values, and blue circles the median. Values for habitat soil are estimates for the records in the field guide (SoilGrids 2.0); those for potting materials are from Kojima et al. (1982), for rice husk charcoal from Miura and Ikeoka, and for peat moss from Pennisi (2023). Rice husk charcoal was measured by a different method, and the figures for peat moss are a general range, so treat these as a guide.
27|<strong>Akadama and Kanuma pumice are slightly acidic.</strong> Akadama is volcanic ash soil from the Kanto region around Tokyo, dried and sieved into grains. Kanuma is pumice thrown out by Mount Akagi in Gunma Prefecture (Xu et al. 2019).
28|<strong>Peat moss is strongly acidic.</strong> It is sphagnum moss that has built up and turned to peat. <strong>Rice husk charcoal is the opposite, alkaline.</strong> It is made by charring rice husks. These two are also used to adjust the pH of potting mixes (Taniyama 2010).
29|Kiryu sand, another Japanese potting material, is slightly acidic like akadama, and vermiculite and perlite are close to neutral (Kojima et al. 1982). Even for materials of the same name, pH varies with the source and the product.
30|The habitat soils of <em>E. obesa</em> and <em>E. multiceps</em> have a pH about 1–2 higher than akadama and Kanuma, while the habitat soil of <em>E. louwii</em> is almost the same as akadama.
31|South Africa is alkaline in the west and acidic in the east
32|<button1>pH</button><button2>Share of sand</button>
33|Soil map of South Africa
50|<span1><span2><i3></i>pH 5.5</span><span4><i5></i>6.2</span><span6><i7></i>7.0</span><span8><i9></i>7.7</span><span10><i11></i>8.5</span><br>pH of the soil at a depth of 0–30 cm (measured in water). Redder is more acidic, bluer more alkaline.</span><span12><span13><i14></i>Sand 40%</span><span15><i16></i>55%</span><span17><i18></i>65%</span><span19><i20></i>75%</span><span21><i22></i>85%</span><br>Share of sand in the fine earth (2 mm or less) at a depth of 0–30 cm.</span><br>Use the buttons above to switch between “pH” and “Share of sand”, and the buttons below to show the records of the species in the field guide. Drawn from SoilGrids 2.0 (ISRIC, CC BY 4.0). Grey areas, such as cities, have no estimate. Shaded relief from WorldClim 2.1 elevation; borders from Natural Earth.
51|Blue areas have alkaline soil, red areas acidic soil. The country is broadly divided into a blue west and a red east. Around Cape Town and along the south coast, the soil is red even though it lies towards the west.
52|This map is a computer estimate of soil properties based on soil observations at about 240,000 places around the world (Poggio et al. 2021). The values were not obtained by measuring the soil at each place.
53|Where there is little rain, soil tends to be alkaline
54|Median soil pH by annual rainfall band
55|0–100
56|1%
58|12%
60|28%
62|27%
64|23%
65|800+
66|10%
67|Annual rainfall (mm)
68|South Africa was divided into six bands by annual rainfall (WorldClim 2.1), and the bars show the median soil pH (SoilGrids 2.0) of each. Drier land is on the left. The percentage under each band is the share of South Africa that the band covers.
69|The difference between west and east closely follows the difference in rainfall seen in <a1>Part 2</a> (in Japanese). Rain washes calcium and magnesium out of the soil. For this reason, soil tends to be acidic where it rains a lot and alkaline where it is dry (Purdue Extension).
70|The graph uses the estimates on the map, but records of soil actually measured show the same tendency. Where annual rainfall is less than 200 mm, 66% had a pH of 7.5 or higher; where it is 800 mm or more, 89% had a pH below 6.5 (WoSIS).
71|What soil do the species in the field guide grow in?
72|These are the 13 species in the field guide, in order of soil pH, highest (most alkaline) first. The large figure is the median, and the figures in brackets are the lowest and highest values. Choose a row of the table to show the records of that species on the map above.
74|Sand
75|Clay
76|Gravel
77|Organic carbon
151|The most alkaline are <em>E. braunsii</em> and <em>E. multiceps</em> (both 8.0), followed by <em>E. pentops</em> (7.9), and <em>E. obesa</em> and <em>E. fusca</em> (both 7.7). <em>E. meloformis</em>, <em>E. globosa</em> and <em>E. cumulata</em> of the Eastern Cape are at 6.5–6.7, slightly acidic and close to neutral. The most acidic are <em>E. tortirama</em> (6.4) and <em>E. louwii</em> (6.3) in the north. The values on this map have an error of about 0.6, so differences of 0.1 or 0.2 can be ignored.
152|“Gravel” in the table means stones larger than 2 mm. The land of <em>E. obesa</em>, <em>E. braunsii</em>, <em>E. multiceps</em> and <em>E. pentops</em> has 16–17% gravel, about twice the median for South Africa as a whole (8%). “Organic carbon” is a guide to the amount of organic matter in the soil.
153|Switch the map to “Share of sand” to see the sandy land that spreads across the northwest. On the Kalahari sand seen in <a1>Part 4</a> (in Japanese), 76% of the soil is sand; for South Africa as a whole, the figure is 62%. Among the species in the field guide, the land of <em>E. pentops</em> is the sandiest, at 77%.
155|@Even if the soil of the habitat is alkaline, plants do not necessarily grow well just because the soil in the pot is brought to the same pH.
163|ISRIC – World Soil Information. SoilGrids 2.0 (CC BY 4.0): <a1>soilgrids.org</a>
164|ISRIC – World Soil Information. WoSIS latest (measured data on soil pH): <a1>isric.org/explore/wosis</a> (retrieved 22 December 2026)
165|Kojima, Sato &amp; Maruyama (1982). Physical and chemical properties of materials for potting media. <em>Japanese Journal of Soil Science and Plant Nutrition</em> 53(1): 53–56 (in Japanese; title translated). <a1>doi:10.20710/dojo.53.1_53</a>
166|Taniyama (2010). Specimens of potting media in the fertiliser and smoke damage exhibition room. <em>Inventory</em> 8: 26–30 (in Japanese; title translated). <a1>NARO repository (PDF)</a>
167|Xu, Sudo &amp; Takagi (2019). About Kanuma pumice, part 1: from mining to product. <em>GSJ Chishitsu News</em> 8(11): 301–307 (in Japanese; title translated). <a1>Geological Survey of Japan (PDF)</a>
168|Miura &amp; Ikeoka. Water treatment using rice husk charcoal. <em>Bulletin of the Tottori Prefectural Small and Medium Livestock Experiment Station</em> 58: 17–21 (in Japanese; title translated; no year of publication in the PDF). <a1>Tottori Prefecture (PDF)</a>
169|Mickelbart, M.V., Stanton, K.M., Camberato, J.J. &amp; Lee, B.D. <em>Soil pH</em>. Purdue Extension HO-240. <a1>ag.purdue.edu</a> (accessed 22 December 2026)
170|Pennisi, B.V. (2023) <em>Essential pH Management in Greenhouse Crops: pH and Plant Nutrition</em>. University of Georgia Cooperative Extension, Bulletin 1256. <a1>fieldreport.caes.uga.edu</a> (accessed 22 December 2026)
176|Annual rainfall (mm)
'''
T=re.sub(r'\|@(.*)',lambda m:'|'+closing(m[1]),T)
FIX=LES+[(r"/^(\d+〜?)(?:mm)?(.*)$/",r"/^([\d–+]+)(.*)$/")]
B=BUILD('soil',T,FIX)
B=[re.sub(r'(\d)g/kg',r'\1 g/kg',x) for x in B]
META=dict(ja=2462,ja_slug='habitat-soil',slug='habitat-soil-en',category='articles',title=REL['南アフリカの土：雨の少ない西はアルカリ性、東は酸性'],desc='The soil where Euphorbia obesa grows wild is slightly alkaline, while akadama and Kanuma pumice are slightly acidic. This article compares the pH of common potting materials with the soils of South Africa where 13 species grow.',js=FIX)
