from habitat import *
T='''
0|The average minimum temperature in July (winter in the Southern Hemisphere) is 8.7°C in Cape Town and −2.3°C in Sutherland, at an elevation of 1,528 m. According to the <em>South Africa Yearbook 2015/16</em>, temperatures in South Africa tend to be lower than in other countries at similar latitudes mainly because of its greater elevation; on the interior plateau, winter nights fall below freezing in places, while the coast is relatively warm even in winter.
1|Cold on winter nights
2|<button1>Average minimum in July</button><button2>Average maximum in January</button>
3|Temperature map of South Africa
20|<span1><span2><i3></i>−6°C</span><span4><i5></i>−3°C</span><span6><i7></i>Below 0°C</span><span8><i9></i>0°C and above</span><span10><i11></i>4°C</span><span12><i13></i>8°C</span><span14><i15></i>12°C</span><br>Average minimum temperature in July (winter in the Southern Hemisphere). Blue areas are below 0°C.</span><span16><span17><i18></i>16°C</span><span19><i20></i>24°C</span><span21><i22></i>28°C</span><span23><i24></i>32°C</span><span25><i26></i>36°C</span><br>Average maximum temperature in January (summer in the Southern Hemisphere).</span><br>Use the buttons above to switch between “Average minimum in July” and “Average maximum in January”, and the buttons below to show the records of the species in the field guide. Drawn from WorldClim 2.1 (1970–2000 normals, grid of about 4.5 km); borders from Natural Earth.
21|The average minimum temperature in July is below 0°C in 22% of the area of South Africa. This is the blue part of the map, which spreads across the interior plateau from around Sutherland in the west to the surroundings of Lesotho in the east, and north to about 26°S. It is below −2°C in 7% of the area, 0–5°C in 55%, and 5°C or higher in 23%. The lowest grid cell was at −6.3°C.
22|The WorldClim values are normals for 1970–2000 (monthly averages). Because they are averages, some nights are colder than this.
23|Elevation and cold
24|Share of grid cells with an average July minimum below 0°C, by elevation band
33|2,500+
34|Elev. (m)
35|Median
36|The grid cells of South Africa were divided into elevation bands of 250 m. The blue bars show the share of cells in each band where the average minimum temperature in July is below 0°C, and the red figures show the median of the average July minimum in that band. Calculated from WorldClim 2.1.
37|Across the grid cells of South Africa, the average minimum temperature in July falls by 0.65°C for every 100 m of elevation, and elevation explains about 70% of the variation between cells (coefficient of determination 0.72). This is almost the same as the difference between Laingsburg and Sutherland seen in <a1>Part 1</a> (in Japanese), about 0.7°C per 100 m.
38|No grid cell below 1,000 m has an average July minimum below 0°C. The share is 8% at 1,000–1,250 m and 52% at 1,250–1,500 m, and above 2,000 m almost all cells are below 0°C.
39|Heat on summer days
40|Switch the map to “Average maximum in January” to see the heat of summer. The average maximum in January is 30°C or higher in 55% of the area and 32°C or higher in 29%, and the highest grid cell was at 37.4°C. It is 35.3°C in Upington, 33.1°C in Laingsburg and 25.1°C in Cape Town.
41|Unlike the winter minimum, the average maximum in January is only weakly related to elevation, with a coefficient of determination of 0.08. Elevation alone explains almost nothing of the heat of summer days.
42|The east coast and the west coast
43|Monthly temperatures in Port Nolloth and Durban
44|Jan
45|Feb
46|Mar
47|Apr
48|May
49|Jun
50|Jul
51|Aug
52|Sep
53|Oct
54|Nov
55|Dec
56|Durban max
57|Durban min
58|Port Nolloth max
59|Port Nolloth min
60|Average monthly maximum (solid lines) and minimum (dashed lines) temperatures in Port Nolloth on the west coast (blue) and Durban on the east coast (brown). Both are coastal towns between 29°S and 30°S. WorldClim 2.1.
61|The warm Agulhas Current flows along the east and south coasts of South Africa, and the cold Benguela Current along the west coast. The difference in temperature between the two currents is considered one of the causes of the large differences in climate and vegetation (<em>South Africa Yearbook 2015/16</em>). Comparing the two coastal towns between 29°S and 30°S, the average minimum temperature in January is 14.1°C in Port Nolloth in the west and 20.6°C in Durban in the east; in July it is 8.4°C and 11.2°C.
62|The difference between day and night
63|Towns in order of the difference between the average maximum and minimum temperatures in July, smallest first.
66|Average min., July
67|Average max., July
68|Day–night difference, July
69|Average max., January
71|The difference is 8–12°C in coastal towns, but about 18°C inland in Upington and Bloemfontein. By elevation band too, the median day–night difference in July is 12.0°C in cells at 0–250 m and 17.4°C at 1,250–1,750 m.
73|For the 13 species in the field guide, the WorldClim values were read at each record site. The table is in order of the median of the average July minimum, lowest first. Choose a species with the buttons below the first map, or by a row of the table, to show its records on the map.
75|Average min., July<br>Median (coldest site)
76|Sites below 0°C
77|Average max., January<br>Median (hottest site)
78|Day–night difference, July<br>(median)
80|Average min., July (coldest site)
82|Average max., January (hottest site)
116|Three species have record sites where the average minimum temperature in July is below 0°C: <em>E. braunsii</em> (16 of 133 sites), <em>E. fusca</em> (6 of 32) and <em>E. multiceps</em> (1 of 74). For <em>E. globosa</em>, <em>E. cumulata</em> and <em>E. meloformis</em> of the Eastern Cape, and <em>E. pentops</em> of Namaqualand, the median is above 6°C. The median of the average maximum in January is 32°C or higher for <em>E. fusca</em>, <em>E. obesa</em>, <em>E. braunsii</em> and <em>E. multiceps</em>, and 27.4°C for <em>E. globosa</em> and <em>E. cumulata</em>.
118|@The minimum winter temperature of the habitat is not necessarily the temperature that a potted plant can withstand.
120|The maps, towns, shares of area and relationships with elevation were calculated from WorldClim 2.1 (1970–2000 normals, 2.5-minute grid, about 4.5 km). The value for a town is that of the grid cell containing its coordinates. The coordinates of towns are from Natural Earth; those of towns not in Natural Earth (Port Nolloth, Sutherland, Laingsburg and Graaff-Reinet) were checked in OpenStreetMap. Shares of area and relationships with elevation were calculated for the grid cells within the borders of South Africa from Natural Earth (not including Lesotho and Eswatini), allowing for the difference in the area of cells with latitude. The values for the species are those at each site in the same records as the maps under “Climate of the habitat” in each article (herbarium specimens in GBIF and observations on iNaturalist). For species shown as quarter-degree squares in the field guide, the value at the centre of the square is used, and for <em>E. brevirama</em> and <em>E. decepta</em> subsp. <em>gamkensis</em> the value at the approximate position of the type locality. The temperatures given in the species articles are averages by region, so they may differ slightly from the medians in this table.
132|Share below 0°C
133|
134| min
135| max
'''
T=re.sub(r'\|@(.*)',lambda m:'|'+closing(m[1]),T)
FIX=LES+[("m + '月'","'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ')[m - 1]")]
B=BUILD('temperature',re.sub(r'\n133\|\n','\n',T),FIX,move=[('<text x="36" y="184" font-size="10"','<text x="36" y="184" font-size="8"'),('<text x="36" y="200" font-size="10"','<text x="36" y="200" font-size="8"')])
META=dict(ja=2411,ja_slug='habitat-temperature',slug='habitat-temperature-en',category='articles',title=REL['南アフリカの気温：冬の夜の冷え込みと夏の昼の暑さ'],desc='The average minimum temperature in July is below 0°C in 22% of South Africa. Maps and graphs show where winter nights are cold and summer days hot, how temperature relates to elevation, and how the east and west coasts differ.',js=FIX)
