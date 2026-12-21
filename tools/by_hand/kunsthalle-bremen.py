"""Kunsthalle Bremen, Am Wall 207, Bremen (Lueder Rutenberg, 1849; rebuilt and enlarged 1899 to 1902, sandstone
front by Eduard Gildemeister, interior by Albert Dunkel, front finished 1904; Werner Duettmann's brick annex of 1982
pulled down in 2009; two cubic wings either side of the old house by Hufnagel Puetz Rafaelian, 2009 to 2011).

Sources: OpenStreetMap way 192685359 ("Kunsthalle Bremen", wikidata Q693591) and its sixteen parts (313504586 to
313504605, 246319400 and 246319433), which carry heights and roof shapes, kept here as they are mapped (copied from
assets/buildings/kunsthalle-bremen.json); the German Wikipedia article (architects, dates, the two flanking new
wings); Wikimedia Commons photographs "KunsthalleBremen-01.jpg" (the sandstone front on Am Wall from the north-east:
two tall storeys under a heavy cornice, the projecting entrance bay with its pediment and the tall slate attic roof
behind it) and "2012-08-08-fotoflug-bremen zweiter flug 0731.JPG" (aerial from the north-east: the old house with its
glazed hall roof and the rows of pyramidal skylights over the top-lit galleries, the flat white west wing and the flat
east wing with a glass band, the Wallanlagen behind).

The photographs agree with the mapped plan and its parts, so nothing is redrawn. Published: the plan (mapped). The
heights are OpenStreetMap's (old house 19 m to the cornice, the attic of the entrance bay 24 m, the skylight roofs
21 to 21.5 m, the hall lantern 22.7 m, the new wings 20 m); none is published by the museum, and they read right
against the people at the entrance steps. Only `v` and the mark are added.

No frame in metres is used: the parts are in [lon, lat]. The front faces north-north-east onto Am Wall (its main
entrance at 53.07297, 8.81365); the Wallanlagen and the moat lie behind it to the south-south-west. The pin sits
inside the old house.
"""

OUTLINE = \
    [[[8.813303, 53.073021], [8.813216, 53.072893], [8.813002, 53.072945], [8.812871, 53.072751], [8.813139,
    53.072686], [8.813094, 53.072619], [8.813203, 53.072593], [8.813193, 53.072578], [8.813227, 53.072569],
    [8.813221, 53.072561], [8.813409, 53.072514], [8.813415, 53.072523], [8.813451, 53.072514], [8.813461,
    53.07253], [8.813567, 53.072504], [8.813612, 53.07257], [8.81392, 53.072495], [8.814051, 53.072689], [8.813879,
    53.072731], [8.813966, 53.072859], [8.813724, 53.072918], [8.813739, 53.07294], [8.813721, 53.072944],
    [8.813727, 53.072954], [8.813582, 53.072989], [8.813576, 53.07298], [8.813564, 53.072983], [8.813549,
    53.072961], [8.813303, 53.073021]]]

# The old house (to its cornice), the entrance bay with its pediment and attic, the skylights, and the two new
# wings of 2011 (west and east, flat, 20 m), as OpenStreetMap maps them.
PARTS = \
    [[[[[8.813564, 53.072983], [8.813739, 53.07294], [8.813637, 53.07279], [8.813462, 53.072833], [8.813564,
    53.072983]]], 19.0, 24.0, 3.0, "mansard", None, 0], [[[[8.813879, 53.072731], [8.813966, 53.072859], [8.813303,
    53.073021], [8.813216, 53.072893], [8.813879, 53.072731]]], 19.0, 21.5, 2.5, "hipped", None, 0], [[[[8.813119,
    53.072691], [8.81325, 53.072884], [8.813002, 53.072945], [8.812871, 53.072751], [8.813119, 53.072691]]], 0,
    20.0, 0, "", None, 0], [[[[8.813451, 53.072514], [8.813513, 53.072606], [8.813255, 53.072669], [8.813193,
    53.072578], [8.813451, 53.072514]]], 19.0, 24.0, 3.0, "hipped", None, 0], [[[[8.813632, 53.072566], [8.813763,
    53.072759], [8.813879, 53.072731], [8.813966, 53.072859], [8.813724, 53.072918], [8.813739, 53.07294],
    [8.813721, 53.072944], [8.813727, 53.072954], [8.813582, 53.072989], [8.813576, 53.07298], [8.813564,
    53.072983], [8.813549, 53.072961], [8.813303, 53.073021], [8.813216, 53.072893], [8.81325, 53.072884],
    [8.813119, 53.072691], [8.813139, 53.072686], [8.813094, 53.072619], [8.813203, 53.072593], [8.813193,
    53.072578], [8.813227, 53.072569], [8.813221, 53.072561], [8.813409, 53.072514], [8.813415, 53.072523],
    [8.813451, 53.072514], [8.813461, 53.07253], [8.813567, 53.072504], [8.813612, 53.07257], [8.813632,
    53.072566]]], 0, 19.0, 0, "", None, 0], [[[[8.813637, 53.07279], [8.813755, 53.072761], [8.813701, 53.072682],
    [8.813584, 53.072711], [8.813637, 53.07279]]], 19.0, 21.5, 2.5, "pyramidal", None, 0], [[[[8.813415, 53.072523],
    [8.813409, 53.072514], [8.813221, 53.072561], [8.813227, 53.072569], [8.813415, 53.072523]]], 19.0, 21.0, 2.0,
    "gabled", None, 1], [[[[8.813285, 53.072778], [8.813405, 53.072749], [8.813462, 53.072833], [8.813342,
    53.072862], [8.813285, 53.072778]]], 19.0, 21.5, 2.5, "hipped", None, 0], [[[[8.813535, 53.072638], [8.813471,
    53.072654], [8.813446, 53.072617], [8.81351, 53.072602], [8.813535, 53.072638]]], 19.0, 20.0, 0, "", None, 0],
    [[[[8.813461, 53.07253], [8.813567, 53.072504], [8.813619, 53.072581], [8.813499, 53.07261], [8.813447,
    53.072533], [8.813461, 53.07253]]], 19.0, 21.5, 2.5, "pyramidal", None, 0], [[[[8.813575, 53.072697], [8.813692,
    53.072668], [8.81363, 53.072578], [8.813513, 53.072606], [8.813575, 53.072697]]], 19.0, 21.5, 2.5, "hipped",
    None, 0], [[[[8.813576, 53.07298], [8.813721, 53.072944], [8.813727, 53.072954], [8.813582, 53.072989],
    [8.813576, 53.07298]]], 19.0, 21.0, 2.0, "gabled", None, 1], [[[[8.813394, 53.072733], [8.813274, 53.072762],
    [8.813218, 53.072679], [8.813338, 53.072649], [8.813394, 53.072733]]], 19.0, 21.5, 2.5, "hipped", None, 0],
    [[[[8.813632, 53.072566], [8.81392, 53.072495], [8.814051, 53.072689], [8.813763, 53.072759], [8.813632,
    53.072566]]], 0, 20.0, 0, "", None, 0], [[[[8.813405, 53.072749], [8.813379, 53.072709], [8.813554, 53.072666],
    [8.813637, 53.07279], [8.813462, 53.072833], [8.813405, 53.072749]]], 19.0, 22.7, 0, "", None, 0], [[[[8.813139,
    53.072686], [8.813146, 53.072696], [8.813268, 53.072666], [8.813216, 53.072589], [8.813094, 53.072619],
    [8.813139, 53.072686]]], 19.0, 21.5, 2.5, "pyramidal", None, 0]]


def draw(h):
    # The front: the two flat new wings, the long two-storey house, and its pedimented entrance bay with the attic.
    mark = ['....###....',
            '...#####...',
            '...#...#...',
            '.#########.',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '##.#...#.##',
            '###########']
    # Seen from Am Wall, looking south-south-west at the sandstone front.
    return {'o': OUTLINE, 'p': PARTS, 'v': 202, 'g': mark}
