"""Anchorage Museum at Rasmuson Center, 625 C Street, Anchorage, Alaska: the block between 6th and 7th Avenues and
A Street, with the museum's lawn (the Common) to the west toward C Street.

Phases: the 1968 museum (Schultz & Maynard) with later rings round it and a centre court under a round skylight; the
1984-86 addition on the 7th Avenue side (Mitchell/Giurgola with Maynard & Partch), tan brick with a colonnade; David
Chipperfield Architects' west wing (opened May 2009, about 8,000 m2): five linear volumes of varying length and height
along the west face of the old building, four storeys, clad in glass with a striped mirror frit, the new entrance under
a black canopy facing the lawn; and the 2017 Rasmuson Wing on the 6th Avenue side (McCool Carlson Green), grey glass.

Sources: OpenStreetMap way 285248750 "Anchorage Museum" (Q4752732) and its seven building parts (all 8 m, no
heights), which miss the 2017 north wing and most of the Chipperfield wing; the outline here is traced from the Esri
World Imagery aerial instead (it lines up with OpenStreetMap's streets to about 2 m). Photographs seen (Wikimedia
Commons): "Around Anchorage (33884033738)" (the west front from the lawn: a lower front volume with a taller one
behind it rising at its north end), "Anchorage Museum at Rasmuson Center 2014", "Anchorage Museum", "Anchorage Museum
at Rasmuson Center" (the canopy), "Anchorage Museum 2007" (the brick 7th Avenue front), "W- SEXTA AVENIDA - panoramio"
(the grey glass north wing at its edge). Dezeen and e-architect give the five volumes, four storeys and 8,000 m2.
Published: nothing in metres. Estimated: every height, from the photographs (front volume about 14 m by counting the
5 m ground-floor glass) and from the aerial's north-falling shadows, scaled so no height needs a sun higher than
Anchorage's 52 degree midsummer noon: the second volume about 17 m, the third about 20 m, the north wing about 17 m.
Plan positions are read from the aerial on a 10 m grid.

Frame: h.site(0) at the pin (which lies on the old building's centre court): `along` runs north, `out` runs east,
in metres.
"""

# (south, north, west, east) in metres north and east of the pin; base, top in m.
PARTS = [
    # Chipperfield's west wing (2009): five linear volumes running north-south, lowest in front.
    ((-14, 39, -53.5, -44.4), 0, 14),     # front volume on the lawn, skylit roof
    ((-7, 50, -44.4, -36.7), 0, 17),      # second volume, longest to the north
    ((-26, 35, -36.7, -31.5), 0, 12),     # narrow third bar, lower; runs south to the service yard
    ((-16, 41, -31.5, -20.5), 0, 20),     # fourth volume, tallest
    ((41, 53, -26, -18.5), 0, 12),        # its north stair block
    ((-30, 23, -20.5, -7.5), 0, 12),      # link between the new wing and the old building
    # the old museum (1968 and rings round it)
    ((-3, 23, -7.5, 48), 0, 10),
    ((0, 20, 5, 27), 0, 13),              # centre court under its round skylight, raised
    ((-3, 23, 48, 62.5), 0, 8),           # east service wing
    ((23, 53, -18.5, 0), 0, 12),          # plant roof
    ((26, 50, -16, -3), 12, 15),          # plant enclosures
    # the 1984-86 addition on 7th Avenue: a tall brick front, the roof stepping down behind
    ((-17, -3, -8, 62.5), 0, 12),
    ((-27, -17, -8, 18), 0, 16),
    ((-25, -17, 18, 62.5), 0, 16),
    ((-29, -25, 18, 62.5), 0, 11),        # colonnade tier on the street
    # the Rasmuson Wing (2017) on 6th Avenue
    ((23, 62, 0, 63), 0, 15),
    ((27, 62, 13, 28), 15, 18),           # raised cross on its roof, north-south arm
    ((33, 46, 0, 63), 15, 18),            # east-west arm
]
CANOPY = ((5, 30, -58, -53.5), 4.5, 5.5)  # the black entrance canopy on the west front

OUTLINE = [(-14, -53.5), (39, -53.5), (39, -44.4), (50, -44.4), (50, -36.7), (41, -36.7), (41, -26), (53, -26),
           (53, 0), (62, 0), (62, 63), (-25, 63), (-29, 62.5), (-29, 18), (-27, 18), (-27, -8), (-30, -8),
           (-30, -20.5), (-26, -20.5), (-26, -36.7), (-7, -36.7), (-7, -44.4), (-14, -44.4)]


def draw(h):
    s = h.site(0)
    p = [h.part(s.box(n0, n1, e0, e1), base, top) for (n0, n1, e0, e1), base, top in PARTS]
    (n0, n1, e0, e1), base, top = CANOPY
    p.append(h.part(s.box(n0, n1, e0, e1), base, top))
    # Its mark: the striped mirror-glass west front, stepping up behind, over the black canopy.
    mark = ['...########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '.#########.',
            '.#.......#.',
            '###########']
    # Seen from the lawn to the west, looking east at Chipperfield's glass front.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 90, 'g': mark}
