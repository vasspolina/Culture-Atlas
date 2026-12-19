"""Deutsches Spionagemuseum, Leipziger Platz 9, Berlin-Mitte: the museum is a tenant on the ground floor of the office,
shop and apartment block at Leipziger Platz 9, on the south side and south-east corner of the octagon; LANGHOF
(Christoph Langhof) for IVG, built October 2001 to May 2003. The museum opened in it in September 2015. The whole
block the pin sits on is drawn, not the museum's floor alone.

Sources: OpenStreetMap (the building, way 1094517797, which carries the museum's node and the address Leipziger Platz
9; its parts 122111243, 1094517792, 218318184 and the low courtyard parts); archimagazine's project page for
Leipziger Platz 9 (architect, dates, storeys, floor areas); Esri World Imagery (the L of the front wing with its
set-back top, the two deep courts, the green-roofed rear wing); Wikimedia Commons photographs "Berlin Spionagemuseum
asv2024-07 img2.jpg" (the corner from the west along the square: sandstone office storeys with deep sills, a top of
balconies and perforated screens set back behind them) and "Berlin-Spionagemuseum-02-Leipziger Platz-Nr9-2023-gje.jpg"
(the entrance front: tall shop openings and a window band, the two-storey plinth). Published: eleven storeys, a
two-storey plinth, five office storeys, four apartment storeys; 1,500 m2 shops, 7,900 m2 offices, 2,400 m2 apartments.
Estimated: the heights, 22.4 m at the front eaves (seven storeys) and 35.2 m for the top (eleven), as OpenStreetMap
counts them, which fit the square's rule of a 22 m eaves line with set-back upper storeys; the 2 m set-back of the
apartment storeys (photographs, aerial view, OpenStreetMap); the low courts at one and two storeys (OpenStreetMap).
The plan follows OpenStreetMap, which matches the aerial view; two small parts the mapped file had picked up on the
west belong to the neighbouring Leipziger Platz 8 and are left out.

The rings are OpenStreetMap's own, in [lon, lat], so no local frame is needed; the front runs east along the square's
south side and turns north-east up its diagonal, where the museum's entrance is.
"""

# The ground the block covers (way 1094517797).
O = [[13.378927, 52.508527], [13.37887, 52.508922], [13.379169, 52.508938], [13.379389, 52.509096],
     [13.379546, 52.509015], [13.379508, 52.508987], [13.37983, 52.508822], [13.379478, 52.508558],
     [13.378927, 52.508527]]
# The eleven-storey front wing: an L along the square with a stem running south between the two courts.
TOP = [[13.37913, 52.508738], [13.379122, 52.508789], [13.379135, 52.508789], [13.379131, 52.50881],
       [13.378888, 52.508797], [13.378873, 52.508904], [13.379183, 52.508923], [13.37941, 52.509085],
       [13.379546, 52.509015], [13.379282, 52.508823], [13.379287, 52.508798], [13.379303, 52.508799],
       [13.379311, 52.508748], [13.37913, 52.508738]]
# The 2 m strip of the office facade in front of the set-back apartment storeys.
FRONT = [[13.37887, 52.508922], [13.378873, 52.508904], [13.379183, 52.508923], [13.37941, 52.509085],
         [13.379389, 52.509096], [13.379169, 52.508938], [13.37887, 52.508922]]
# The seven-storey rear wing along the south side.
REAR = [[13.37913, 52.508738], [13.379138, 52.508686], [13.379153, 52.508686], [13.379158, 52.508658],
        [13.37891, 52.508644], [13.378927, 52.508527], [13.379478, 52.508558], [13.379648, 52.508685],
        [13.379307, 52.508667], [13.379304, 52.508693], [13.379318, 52.508694], [13.379311, 52.508748],
        [13.37913, 52.508738]]
# The west court: two storeys, with a one-storey half-round against its west wall.
WEST_COURT = [[13.379131, 52.50881], [13.379135, 52.508789], [13.379122, 52.508789], [13.379138, 52.508686],
              [13.379153, 52.508686], [13.379158, 52.508658], [13.378927, 52.508644], [13.378967, 52.508656],
              [13.379, 52.508677], [13.379019, 52.508704], [13.37902, 52.508726], [13.379012, 52.508747],
              [13.378986, 52.508772], [13.378947, 52.508789], [13.3789, 52.508796], [13.379131, 52.50881]]
HALF_ROUND = [[13.378888, 52.508797], [13.378936, 52.508792], [13.378977, 52.508777], [13.379007, 52.508754],
              [13.379019, 52.508733], [13.379019, 52.508704], [13.379, 52.508677], [13.378967, 52.508656],
              [13.378927, 52.508644], [13.37891, 52.508644], [13.378888, 52.508797]]
# The east court: one storey, and two storeys against the east diagonal.
EAST_COURT = [[13.379402, 52.508672], [13.379307, 52.508667], [13.379304, 52.508693], [13.379318, 52.508694],
              [13.379303, 52.508799], [13.379287, 52.508798], [13.379282, 52.508823], [13.379508, 52.508987],
              [13.3797, 52.508889], [13.379402, 52.508672]]
EAST_EDGE = [[13.379402, 52.508672], [13.3797, 52.508889], [13.37983, 52.508822], [13.379648, 52.508685],
             [13.379402, 52.508672]]


def draw(h):
    part = h.part
    p = [
        part(TOP, 0, 35.2),
        part(FRONT, 0, 22.4),
        part(REAR, 0, 22.4),
        part(WEST_COURT, 0, 6.4),
        part(HALF_ROUND, 0, 3.2),
        part(EAST_COURT, 0, 3.2),
        part(EAST_EDGE, 0, 6.4),
    ]
    # Its mark: the front, the apartment storeys set back over five office storeys and the tall plinth openings.
    mark = ['.#########.',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the square, looking south-east at the diagonal front with the museum's entrance.
    return {'o': [O], 'p': p, 'v': 130, 'g': mark}
