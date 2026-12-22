"""National Museum of the Republic of Kazakhstan, Tauelsizdik Avenue 54, Independence Square, Astana (Vladimir Laptev,
built 2013-2014, opened 2 July 2014).

Seven blocks of white marble and blue glass. Seen from the plaza and the Saka fountain on its north-west side, they step
up from a low wing at the north-east end to a tall white and glass tower over the entrance at the west tip. On the aerial
the blocks fan out eastward from that tip as long wedges with red roofs, two to the south and four to the north.

Sources: OpenStreetMap way 1381418247 (the outline, tourism=museum) and its six building:part ways 1381418235 to
1381418240, tagged 9, 6, 5, 3, 6 and 5 levels. The Esri World Imagery aerial shows the wedge roofs inside that outline
to within a few metres, so the outline and the parts are kept as mapped. Photographs seen: the ru.wikipedia lead image
"National museum of Kazakhstan.JPG" (from a tower block to the north-west, over the fountain); Commons
"National Museum of Kazakhstan 02" to "04" (the fountain and the views from the museum's plaza); interior photographs.
Published: seven blocks, 2 to 9 storeys (Karavan, Wikipedia), 74,000 m2 in all. No height in metres is published.
Estimated: every height. The museum's floors are tall (an atrium rises the full height), so about 4.6 m a level, checked
against the lead photograph, where the tower stands about three times as high as the low north-east wing. The tower is
drawn as the west 40 m of the 9-level part: the lead photograph shows a tall white and glass block over the entrance,
and on the aerial the longest shadow falls from that tip. The rest of that part is drawn lower.

Frame: h.site(0) at the pin: `along` runs north, `out` runs east, in metres. The parts are the mapped [lon, lat] rings.
"""

OUTLINE = [[71.4675246, 51.1181698], [71.4677134, 51.1183234], [71.4677507, 51.1183172], [71.4677507, 51.1183335],
           [71.468412, 51.1182273], [71.4685754, 51.118201], [71.4688112, 51.1181982], [71.4687815, 51.1182179],
           [71.4689611, 51.1182712], [71.4689604, 51.1183151], [71.4694393, 51.1183204], [71.4694378, 51.1184081],
           [71.4692763, 51.1184058], [71.4693806, 51.1184954], [71.4694166, 51.1185048], [71.4694104, 51.1185188],
           [71.4698835, 51.1186213], [71.4698535, 51.118676], [71.4697309, 51.1186471], [71.4696716, 51.1186523],
           [71.4697519, 51.1187665], [71.4705287, 51.1191183], [71.4705024, 51.1190792], [71.470727, 51.118892],
           [71.4708155, 51.1189003], [71.4707597, 51.1188663], [71.4708171, 51.1188241], [71.4706847, 51.1187948],
           [71.4706313, 51.1187613], [71.4707897, 51.118499], [71.4708829, 51.1185002], [71.470807, 51.1184722],
           [71.4708876, 51.118337], [71.4705994, 51.1183335], [71.4705281, 51.1183127], [71.4705543, 51.1179222],
           [71.4706303, 51.1179061], [71.4705593, 51.1178942], [71.4705624, 51.1178289], [71.4698916, 51.1179451],
           [71.4697912, 51.1179625], [71.4698049, 51.1177855], [71.4697278, 51.1177985], [71.4697042, 51.1177417],
           [71.4696782, 51.1176791], [71.4700303, 51.117616], [71.4699434, 51.1175209], [71.4700129, 51.1174741],
           [71.4699136, 51.1174928], [71.4696751, 51.1172979], [71.46969, 51.1172418], [71.4688214, 51.1178135],
           [71.4684422, 51.1179533], [71.4681329, 51.1180673], [71.4680631, 51.1180791], [71.4675246, 51.1181698]]

# (ring, top m), the mapped building:part ways; the 9-level part is split below.
PARTS = [
    # 1381418236, 6 levels: the broad middle block east of the pin
    ([[71.4687815, 51.1182179], [71.4689611, 51.1182712], [71.4689604, 51.1183151], [71.4694393, 51.1183204],
      [71.4705994, 51.1183335], [71.4705281, 51.1183127], [71.4705543, 51.1179222], [71.4706303, 51.1179061],
      [71.4705593, 51.1178942], [71.4705624, 51.1178289], [71.4698916, 51.1179451], [71.4697912, 51.1179625],
      [71.4697739, 51.118187], [71.4688112, 51.1181982], [71.4687815, 51.1182179]], 28.0),
    # 1381418237, 5 levels
    ([[71.4692763, 51.1184058], [71.4693806, 51.1184954], [71.4694166, 51.1185048], [71.4694104, 51.1185188],
      [71.4698835, 51.1186213], [71.4706847, 51.1187948], [71.4706313, 51.1187613], [71.4707897, 51.118499],
      [71.4708829, 51.1185002], [71.470807, 51.1184722], [71.4708876, 51.118337], [71.4705994, 51.1183335],
      [71.4694393, 51.1183204], [71.4694378, 51.1184081], [71.4692763, 51.1184058]], 23.0),
    # 1381418238, 3 levels: the low north-east wing
    ([[71.4696716, 51.1186523], [71.4697519, 51.1187665], [71.4705287, 51.1191183], [71.4705024, 51.1190792],
      [71.470727, 51.118892], [71.4708155, 51.1189003], [71.4707597, 51.1188663], [71.4708171, 51.1188241],
      [71.4706847, 51.1187948], [71.4698835, 51.1186213], [71.4698535, 51.118676], [71.4697309, 51.1186471],
      [71.4696716, 51.1186523]], 14.0),
    # 1381418239, 6 levels: the inner south wedge
    ([[71.4681329, 51.1180673], [71.4684422, 51.1179533], [71.4688214, 51.1178135], [71.4696702, 51.1175006],
      [71.469623, 51.1175458], [71.4696782, 51.1176791], [71.4697042, 51.1177417], [71.4697278, 51.1177985],
      [71.4681329, 51.1180673]], 27.0),
    # 1381418240, 5 levels: the outer south wedge
    ([[71.4688214, 51.1178135], [71.46969, 51.1172418], [71.4696751, 51.1172979], [71.4699136, 51.1174928],
      [71.4700129, 51.1174741], [71.4699434, 51.1175209], [71.4700303, 51.117616], [71.4696782, 51.1176791],
      [71.469623, 51.1175458], [71.4696702, 51.1175006], [71.4688214, 51.1178135]], 22.0),
]

# 1381418235, 9 levels, in metres (north, east) from the pin, cut at 88 m west of it into the tower and the long block.
TOWER = [(-7, -130), (10, -117), (10, -114), (12, -114), (5.2, -88), (-17.8, -88), (-17, -92)]
LONG = [(5.2, -88), (0, -68), (-3, -56), (-4, -40), (-5, 27), (-30, 29), (-49, 30), (-48, 24), (-18, -87), (-17.8, -88)]


def draw(h):
    s = h.site(0)
    part = h.part
    p = [part(ring, 0, top) for ring, top in PARTS]
    p.append(part(s.ring(LONG), 0, 34.0))
    p.append(part(s.ring(TOWER), 0, 42.0))
    # Its mark: white blocks stepping up from the low wing to the tall tower over the entrance.
    mark = ['........##.',
            '........##.',
            '......####.',
            '......####.',
            '....######.',
            '....#######',
            '..#########',
            '.##########',
            '###########']
    # Seen from the plaza and fountain on the north-west, looking south-east.
    return {'o': [OUTLINE], 'p': p, 'v': 135, 'g': mark}
