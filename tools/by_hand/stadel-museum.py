"""Staedel Museum, Schaumainkai 63, Frankfurt am Main. Covers the whole museum block between the Schaumainkai, the
Holbeinstrasse and the garden: the main building on the river (Oskar Sommer, 1874 to 1878, neo-Renaissance sandstone,
damaged in the war and rebuilt), the Gartenfluegel behind it (Hermann von Hoven and Franz Heberer, 1921), the
exhibition wing on the Holbeinstrasse (Gustav Peichl, 1990), and the Gartenhallen under the garden (schneider+schumacher,
built 2009 to 2012, opened February 2012). The Gartenhallen lie about 8 m underground. The only thing of them that
shows above ground is the lawn, which bulges into a low mound over the centre of the hall, set with 195 round
skylights. The Staedelschule and the houses on the Duererstrasse are not part of this file.

Sources: OpenStreetMap ways 794404905 ("Hauptgebaeude Staedel Museum (Mainfluegel)", Q163804), 232461876
("Gartenfluegel"), 35322719 ("Westfluegel", Peichl 1990): their rings are kept as the outline, and the plan is taken
from them. Way 794404903 is the underground hall and 794404904 the lawn ("Staedel Garten"); together they give the
mound's extent. The German Wikipedia article says the extension is about 3000 m2. A TU Braunschweig paper (Kloft,
Stahlbau 2012) says the halls lie about 8 m below ground, with 195 round skylights on a 3.7 m grid that grow from
1.5 m across at the edge to 2.5 m at the centre of the bulge. Architectural Record gives the ceiling's apex as about
27 ft (8.2 m) at the centre. Wikimedia Commons: "Frankfurt am Main, Blick ueber den Main zum Staedel-Museum.jpg" (the
river front from the north bank: two storeys with a balustrade, a central risalit with a raised attic, the dome on a
drum just behind it, and a plain, slightly taller block at the west end), "Staedel-erweiterungs-modell-2009-ffm-001.jpg"
(the competition model seen from the Holbeinstrasse: the dome set back behind the front range, lower top-lit
galleries behind, the long Gartenfluegel, Peichl's white wing with raised roof lights, and the skylit lawn),
"Staedel, west side.jpg" and "Staedel, Frankfurt, from garden.jpg" (the side elevations and the garden).

Published: the plan, the hall's depth and ceiling apex, and the skylight grid. Estimated from the river photograph,
scaled by the 77 m front (about 9.5 px per metre): cornice 18.7 m, balustrade 20.5 m, risalit attic 21.5 m, west block
22 m, drum 23.5 m, dome 29 m, about 15 m across as seen. The rear galleries are put at 16 m with glazed roofs, the
Gartenfluegel at 14 m and the Peichl wing at 14 m with roof lights to 16 m, all from the model. The mound is put at
2 m at its crown: the 8.2 m apex of the ceiling, less a roof slab and soil over a hall about 8 m deep. The 195
skylights are not drawn one by one.

Frame: `along` runs north-east (bearing 53.5) with the river front, from the Holbeinstrasse end to the Duererstrasse
end. `out` runs south-east, away from the river: the front is at out -8 to -11.5, the garden at out 60 to 110.
"""
import math

MAIN = [[8.674205, 50.1031657], [8.6741662, 50.1031994], [8.6741571, 50.103195], [8.6740992, 50.1032452],
        [8.6742737, 50.103328], [8.6743086, 50.1032978], [8.6744412, 50.1033608], [8.6741878, 50.1035804],
        [8.6740616, 50.1035205], [8.6740916, 50.1034945], [8.6738692, 50.1033889], [8.6738596, 50.1033972],
        [8.673852, 50.1033936], [8.6738394, 50.1034045], [8.6738023, 50.1033869], [8.6738142, 50.1033765],
        [8.6737769, 50.1033588], [8.6737372, 50.10334], [8.6737233, 50.1033521], [8.6736882, 50.1033355],
        [8.6737012, 50.1033243], [8.6736936, 50.1033207], [8.6737049, 50.1033108], [8.6734837, 50.1032058],
        [8.6734541, 50.1032315], [8.6733231, 50.1031693], [8.6733883, 50.1031128], [8.6734057, 50.103121],
        [8.6735223, 50.1030199], [8.67354, 50.1030283], [8.6735853, 50.102989], [8.6736814, 50.1030347],
        [8.6737117, 50.1030084], [8.6736441, 50.1029764], [8.67377, 50.1028673], [8.6738366, 50.1028989],
        [8.673876, 50.1028648], [8.674305, 50.1030684], [8.6742375, 50.103127], [8.6742454, 50.1031308],
        [8.674205, 50.1031657]]
GARDEN_WING = [[8.673876, 50.1028648], [8.6737717, 50.102814], [8.6738225, 50.1027703], [8.6738124, 50.1027655],
               [8.673809, 50.1027684], [8.6737662, 50.1027479], [8.6737695, 50.102745], [8.6737616, 50.1027412],
               [8.6737893, 50.1027173], [8.6737968, 50.1027209], [8.6737999, 50.1027183], [8.6738436, 50.1027392],
               [8.6738397, 50.1027425], [8.6738484, 50.1027466], [8.6739018, 50.1027008], [8.6741774, 50.1028326],
               [8.6741971, 50.1028157], [8.6744511, 50.1029371], [8.6744362, 50.10295], [8.6747194, 50.1030854],
               [8.6745836, 50.1032022], [8.674305, 50.1030684], [8.673876, 50.1028648]]
PEICHL = [[8.6742378, 50.102326], [8.6742121, 50.1023455], [8.6742436, 50.10236], [8.6741973, 50.1024021],
          [8.6741389, 50.1024529], [8.6739575, 50.102612], [8.6739409, 50.1026056], [8.6739255, 50.1025997],
          [8.6737893, 50.1027173], [8.6737616, 50.1027412], [8.6737105, 50.1027867], [8.6735361, 50.1027054],
          [8.6740068, 50.1022965], [8.6742378, 50.102326]]

DOME = (-0.1, 14.0)     # behind the risalit, on the axis of the entrance
MOUND = (0.0, 85.0)     # the crown of the lawn, over the centre of the hall


def draw(h):
    s = h.site(53.5, 50.1032949, 8.6738582)
    part = h.part
    p = []
    # The river front: two storeys with a balustrade, from the west block to the east corner pavilion.
    p.append(part(s.box(-27.4, 26.6, -7.9, 8.0), 0, 20.5))
    # The east corner pavilion and the east wing running back from it, at the front's height.
    p.append(part(s.box(26.6, 37.8, -11.5, 18.9), 0, 20.5))
    # The west block at the Holbeinstrasse end: plain stone, a little above the balustrade.
    p.append(part(s.ring([(-39.0, -11.5), (-27.4, -11.5), (-27.4, 10.3), (-37.5, 10.3), (-37.5, -3.7), (-39.0, -3.7)]), 0, 22.0))
    # The central risalit with the entrance and its raised attic.
    p.append(part(s.box(-7.1, 6.9, -10.8, 8.0), 0, 21.5))
    # Behind the front: top-lit galleries under low glazed roofs.
    p.append(part(s.box(-27.4, 10.5, 8.0, 39.2), 0, 14.0))
    p.append(part(s.box(-27.4, 10.5, 8.0, 39.2), 14.0, 16.0, 2.0, 'hipped'))
    p.append(part(s.box(10.5, 26.6, 8.0, 14.7), 0, 16.0))
    p.append(part(s.box(10.5, 11.4, 14.7, 39.2), 0, 14.0))
    # The west wing behind the west block, and the link back to the Gartenfluegel.
    p.append(part(s.box(-35.9, -27.4, 10.3, 19.4), 0, 16.0))
    p.append(part(s.box(-33.4, -27.4, 19.4, 34.5), 0, 16.0))
    p.append(part(s.box(-27.5, -27.4, 34.5, 39.2), 0, 16.0))
    # The dome over the stair hall: a drum just clearing the balustrade, a ribbed dome with a flat glazed top.
    p.append(part(s.circle(*DOME, 8.0), 0, 23.5))
    p.append(part(s.circle(*DOME, 7.6), 23.5, 29.0, 5.5, 'dome'))
    # The Gartenfluegel of 1921 between the main building and the garden, with long roof lights.
    p.append(part(s.ring([(-36.8, 39.2), (35.5, 39.2), (35.5, 55.3), (10.3, 55.3), (10.3, 57.2), (-12.3, 57.2),
                          (-12.3, 55.0), (-36.8, 55.0)]), 0, 14.0))
    p.append(part(s.box(-30.0, 30.0, 44.0, 50.0), 14.0, 15.5))
    # The stair link from the Gartenfluegel to Peichl's wing.
    p.append(part(s.box(-42.2, -36.8, 45.0, 49.1), 0, 12.0))
    # Peichl's wing of 1990 on the Holbeinstrasse, with four raised roof lights.
    p.append(part(s.ring([(-57.5, 39.1), (-42.1, 39.2), (-42.2, 65.1), (-39.5, 65.3), (-39.7, 100.0),
                          (-42.6, 100.0), (-42.4, 102.8), (-57.6, 95.7)]), 0, 14.0))
    for o0 in (46.0, 58.0, 70.0, 82.0):
        p.append(part(s.box(-54.0, -45.0, o0, o0 + 7.0), 14.0, 16.0))
    # The Gartenhallen: the lawn over the hall bulges into a low mound with the skylights in it, here in steps.
    for i, (ra, ro, top) in enumerate([(31.0, 21.0, 0.5), (26.0, 17.5, 1.0), (19.5, 13.0, 1.5), (11.5, 7.5, 2.0)]):
        ring = s.ring([(MOUND[0] + ra * math.cos(k * 0.17453), MOUND[1] + ro * math.sin(k * 0.17453))
                       for k in range(36)])
        p.append(part(ring, top - 0.5, top))
    return {
        'o': [MAIN, GARDEN_WING, PEICHL],
        'p': p,
        'v': 144,   # looking south-east from the Main: the river front with the risalit and the dome
        'g': [
            '...........',
            '....###....',
            '...#####...',
            '...#####...',
            '..........#',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...........',
        ],
    }
