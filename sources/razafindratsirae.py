from lib import *
s=Src('razafindratsirae'); POPUP(s)
N='<em>Euphorbia razafindratsirae</em>'
B=[
P(N+' <small>Lavranos</small><br>Origin: Madagascar'),
P('This euphorbia grows near Tongobory, in southwestern Madagascar.<br>It was described by Lavranos in 2002.<br>The species is named after Alfred Razafindratsira, a botanist and horticulturist from Madagascar.<br>He is known for his great contribution to the discovery and conservation of the island’s endemic plants, and it was he who collected the specimen of <em>E. razafindratsirae</em>, in 1999.<br><em>E. alfredii</em>, described by Rauh, is also named after him, which gives an idea of how much he contributed.'),
COLS(BARE(s,630,'Euphorbia razafindratsirae in a pot, with a thick base and spreading branches'),BARE(s,631,'Euphorbia razafindratsirae in a pot, seen from above')),
P('It is currently treated as a synonym of <em>E. mangokyensis</em>, but this appears to be a mistake.'),
P('Euphorbias of the <em>E. milii</em> (crown of thorns) group are hard to identify, but this one is fairly easy to recognise, because its leaves bear fine hairs.<br>It forms a large tuberous root underground, so it is an interesting species to grow on from seed. Unfortunately, plants grown from cuttings show no sign of making a tuberous root, however many years I grow them. To enjoy this species to the full, it is best to get a seedling.'),
COLS(s.PIC(632,'Leaf of Euphorbia razafindratsirae with fine hairs and a wavy red margin','Fine hairs, and a beautiful wavy leaf edged in red (cultivated plant)'),
 s.PIC(633,'Leaf of Euphorbia razafindratsirae with long hairs','The length of the hairs varies from plant to plant. Seen from a distance, long-haired leaves have a beautiful silvery look (cultivated plant)')),
COLS(BARE(s,634,'Cyathia of Euphorbia razafindratsirae'),
 s.PIC(635,'Branch of Euphorbia razafindratsirae with conspicuous spines','Spines are conspicuous on new branches, but gradually wear away (cultivated plant)')),
P('It is easy to grow and not at all fussy. It is also fairly tolerant of cold, and can overwinter at about 5°C. It depends on the growing conditions, of course, but I think it would probably survive down to nearly 0°C if kept away from frost.<br>Seedlings flower in less than a year, so it is also easy to propagate.<br>In one sense, though, propagating it is tricky. It crosses readily with related species growing nearby, so you need to manage it carefully to avoid unwanted hybrids.'),
P('The hardest thing about '+N+' may be how to say its name.<br>Personal names in Madagascar are often long. Following the pronunciation rules of Malagasy, Razafindratsira divides into Ra-za-fin-dra-tsi-ra. The “ts” is said to be pronounced a little differently from an English “t” followed by “s”.'),
s.WPIC(636,'Two-year-old seedling of Euphorbia razafindratsirae with a swollen base','A two-year-old seedling. The tuberous root gradually gets bigger. It also grows fast (cultivated plant)',399),
H('Climate of the habitat'),
P('I looked at the recorded locality on a map and in climate data. The only record with coordinates is the specimen that Razafindratsira collected near Tongobory in 1999.'),
s.CHART([
('ラザフィンドラツィラエの記録地点の地図','Map of the recorded locality of Euphorbia razafindratsirae'),
('標本（1件）','Specimen (1)'),('気候を読んだ範囲（約10km四方）','Area used for the climate data (about 10 km square)'),
('ラベルは「Tongobory の町の近く」で、位置は町の付近として記録されたもの','The label says “near the town of Tongobory”, and the position is recorded as somewhere near the town'),
('点をクリックすると記録の詳細が出ます。＋／−で拡大・縮小。記録：GBIF（標本）、2026年12月取得。GBIF などでは <i>E. mangokyensis</i> にまとめられていますが、本文のとおり別の種として扱い、<i>E. razafindratsirae</i> の名前の標本だけを載せています（同じ採集の重複は1件にまとめました）。地図：OpenFreeMap'+OFM,
 CLICK+'Records: GBIF (specimens), retrieved December 2026. GBIF and others include this species in <i>E. mangokyensis</i>, but here it is treated as a separate species, as explained in the text, and only specimens under the name <i>E. razafindratsirae</i> are shown (duplicates of the same collection are counted as one). '+AREA),
('月別降水量・Tongobory 付近','Monthly rainfall, near Tongobory'),('年635mm・9%が4〜9月','635 mm a year, 9% of it in April–September'),
('月別の最高・最低気温・Tongobory 付近',TT+'near Tongobory'),('最高 35℃（11月）／最低 11℃（7月）','Highest maximum 35°C (November), lowest minimum 11°C (July)'),
('濃い棒は4〜9月（南半球の冬）。気温は月平均の最高・最低で、点に触れると値が出ます。WorldClim 2.1（1970〜2000年の平年値、約4.5km格子、Fick &amp; Hijmans 2017）を、標本の位置を中心とした約10km四方の格子（12）で読み取り、平均しました。格子の標高は約80〜200mです。',
 'Dark bars mark April–September, winter in the Southern Hemisphere. '+TIP+'Values are averages of the 12 grid cells in an area about 10 km square centred on the position of the specimen, from '+WCT+'. The altitude of the grid cells is about 80–200 m.'),
]),
P('Annual rainfall is about 630 mm. It is concentrated in December to February, and there is almost none from April to October. The average maximum is 28–35°C throughout the year, and the average minimum in July is about 11°C.'),
H('Related articles'),
UL([ja('/blog/reading-names-and-labels/','How to read names and labels')+' (in Japanese): the abbreviations and symbols used with scientific names',
ja('/zukan/euphorbia-tulearensis/','<em>Euphorbia tulearensis</em>')+' (in Japanese): a species from Madagascar listed in CITES Appendix I',
ja('/zukan/euphorbia-cap-saintemariensis/','<em>Euphorbia cap-saintemariensis</em>')+' (in Japanese): a Critically Endangered species from the southernmost tip of Madagascar']),
H('References'),
UL([ext('https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:20006321-1','Plants of the World Online (Kew): Euphorbia razafindratsirae')+' (treated as a synonym of <em>E. mangokyensis</em>)']),
]
META=dict(ja=595,ja_slug='euphorbia-razafindratsirae',category='field-guide',title='Euphorbia razafindratsirae',slug='euphorbia-razafindratsirae-en',desc='Euphorbia razafindratsirae is a relative of the crown of thorns from southwestern Madagascar. This page covers the person it is named after, how its hairy leaves help to identify it, growing a tuberous root from seed, and cultivation.')
