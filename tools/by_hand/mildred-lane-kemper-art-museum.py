"""Mildred Lane Kemper Art Museum, Washington University in St. Louis, 1 Brookings Drive (Fumihiko Maki, Maki and
Associates with Shah Kawasaki Architects, opened 2006; north addition KieranTimberlake, opened September 2019).

The record stands for the museum building: Maki's limestone-clad block with the 2019 addition on its north side,
facing Tisch Park. The neighbouring Walker Hall (Maki, 2006, to the east), Weil Hall (to the west) and Steinberg Hall
(to the south) are separate buildings and are not drawn.

Sources: OpenStreetMap way 120125032 "Mildred Lane Kemper Art Museum" (wikidata Q6129019), whose outline already
includes the 2019 steel facade as a pleated line; the Esri World Imagery aerial, on which that outline sits within about
1.5 m. Photographs seen: Wikimedia Commons "Kemper Art Museum at Wash U.jpg" (the north side before 2019, looking
south: a low glazed entrance pavilion, a clerestory block to the east, a raised metal-clad box behind and saw-tooth
skylights over the west galleries); the Sam Fox School's photographs "The Kemper Art Museum and Weil Hall from the north
side of Tisch Park" (2019, looking south) and a dusk view from the north-west; St. Louis Public Radio's photograph of the
steel facade (2019); KieranTimberlake's two renderings (2019).
Published: the 2006 building is 65,000 sq ft; its galleries off the atrium have 25 ft (7.6 m) ceilings under skylights
and clerestories (WashU); the 2019 addition is 5,600 sq ft with a 2,700 sq ft gallery, and its pleated polished
stainless-steel facade is 34 ft (10.4 m) tall (KieranTimberlake, St. Louis Public Radio; Wikipedia also gives 30 ft).
Estimated: the main roof at 10 m (25 ft galleries on a floor raised about a metre); the glass lobby at 8.3 m and its
set-back (about 7 m behind the steel face, from the aerial, which shows it further north than OpenStreetMap's corner),
both scaled against the steel facade in the photograph from the park; the east clerestory block at 11.5 m and the
raised central box at 13.5 m, from the photographs and the shadows on the aerial; the four saw-tooth skylights, their
places counted on the aerial, rising 3 m above the roof.

Frame: h.site(97.1) at the pin, on the campus grid: `along` runs east along the north (park) face, `out` runs south,
in metres; the steel facade is at out = -37, the south wall at out = 26.
"""

AXIS = 97.1

# The 2019 steel facade as OpenStreetMap maps it, its pleats included, west to east (along, out).
PLEATS = [(-12.1, -36.4), (-12.5, -36.5), (-12.4, -37.3), (-11.1, -36.9), (-9.8, -37.3), (-8.3, -37.0), (-7.1, -37.3),
          (-5.6, -36.9), (-4.2, -37.3), (-2.9, -36.9), (-1.5, -37.3), (-0.1, -37.0), (1.3, -37.2), (2.7, -36.9),
          (4.0, -37.3), (5.4, -36.9), (6.7, -37.3), (8.2, -36.9), (9.6, -37.3), (10.8, -36.9), (12.2, -37.3),
          (12.4, -36.5), (12.0, -36.4)]

# Maki's block, from OpenStreetMap's outline: north face, the stepped east side, the south wall and the notched west.
MAIN = [(-27.0, -24.0), (-12.1, -24.0), (12.0, -24.5), (21.8, -24.6), (21.8, -13.1), (27.4, -13.0), (27.4, 11.3),
        (21.9, 11.4), (21.9, 26.0), (-21.6, 25.9), (-21.6, 11.4), (-26.9, 11.2)]

LOBBY_N = -31.0


def draw(h):
    s = h.site(AXIS)
    part = h.part
    p = []
    # Maki's limestone block, at gallery-roof height.
    p.append(part(s.ring(MAIN), 0, 10.0))
    # The clerestory block on the north-east corner, a little higher.
    p.append(part(s.box(12.0, 21.8, -24.6, -13.0), 0, 11.5))
    # The raised metal-clad box over the middle of the building.
    p.append(part(s.box(-10.0, 15.0, -17.0, 6.0), 10.0, 13.5))
    # Four saw-tooth skylights over the west galleries, running east-west, their glazed slopes to the north.
    for o0 in (-15.4, -10.0, -4.6, 0.8):
        p.append([[s.box(-26.0, -11.5, o0, o0 + 4.0)], 10.0, 13.0, 3.0, 'skillion', round(AXIS - 90, 1), 0])
    # 2019: the pleated stainless-steel gallery facing the park, and the glass lobby set back to its west.
    p.append(part(s.ring(PLEATS + [(12.0, -24.5), (-12.1, -24.0)]), 0, 10.4))
    p.append(part(s.box(-27.0, -12.1, LOBBY_N, -24.0), 0, 8.3))
    outline = [(-27.0, LOBBY_N), (-12.1, LOBBY_N)] + PLEATS + MAIN[2:]
    # Its mark: the pleated steel face, with the glass lobby beside it and the saw-tooth skylights behind.
    mark = ['........#.#',
            '.......####',
            '#.#.#.#....',
            '#.#.#.#####',
            '#.#.#.##..#',
            '#.#.#.##..#',
            '#.#.#.##..#',
            '###########']
    # Seen from Tisch Park, looking south-south-east at the steel facade with the lobby to its right.
    return {'o': [s.ring(outline)], 'p': p, 'v': 165, 'g': mark}
