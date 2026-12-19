"""State Museum of the History of the Temurids (Amir Timur Museum), Amir Timur Avenue, Tashkent (opened 18 October 1996).

A round, three-storey building on a raised granite terrace: a ring of slender white columns stands before a recessed
round wall with pointed-arch windows and doors, and carries a wide overhanging cornice and a white crenellated parapet
with a post over each column; behind the parapet a ribbed turquoise dome, after the Gur-e-Amir in Samarkand, with a gilt
finial. The main stair faces south-east, onto the plaza towards Amir Timur Square, between a granite wall on its right
and a stepped fountain on its left.

Sources: the Wikipedia articles (English and Russian: round, three storeys, opened 1996, the Gur-e-Amir dome); the
frontal photograph on Wikimedia Commons ("Amir Timur Museum, Taskhent (...).jpg"); Esri satellite imagery; and what
OpenStreetMap maps (assets/buildings/<id>.json), whose plan fits the imagery well: the terrace ring (radius 37 m),
the roof's rim (31.5 m), the round wall (27 m), twelve columns at 28.6 m and the dome (14.5 m), but at heights of only
1, 7, 10 and 16 m. No height is published. The heights here are estimates from the photograph, scaled by the mapped
widths: terrace 2.6 m, columns to 14 m, cornice to 16.5 m, parapet to 19 m (its posts to 19.8 m), the dome's top at
about 29 m and the finial to 33 m. The columns are set evenly at the mapped spacing (14 round, two more than mapped,
where the map leaves a gap on the north-west); the stair is read from the satellite view.

The frame is set at the middle of the rotunda: `along` runs north, `out` east; the stair runs out to the south-east.
"""
import math

C = (41.3136846, 69.2789917)    # the rotunda's middle


def draw(h):
    s = h.site(0, *C)
    part = h.part
    p = []
    # The granite terrace the building stands on, and the stair down to the plaza on the south-east.
    p.append(part(s.circle(0, 0, 36.8, 48), 0, 2.6))
    st = h.site(130, *C)       # along: out from the middle towards the plaza
    p.append(part(st.box(35, 39.5, -11, 11), 0, 1.75))
    p.append(part(st.box(39, 43.5, -11, 11), 0, 0.85))
    # The round wall with its arched windows, set back behind the colonnade.
    p.append(part(s.circle(0, 0, 27.0, 48), 2.6, 14.0))
    # The colonnade: fourteen slender columns.
    cols = [22 + i * 360 / 14 for i in range(14)]
    for b in cols:
        a, o = 28.6 * math.cos(math.radians(b)), 28.6 * math.sin(math.radians(b))
        p.append(part(s.circle(a, o, 0.6, 10), 2.6, 14.0))
    # The overhanging cornice: one wide disc that roofs the colonnade, its top the roof terrace.
    p.append(part(s.circle(0, 0, 31.5, 48), 14.0, 16.5))
    # The crenellated parapet round the rim, in four quarters, with a post over each column.
    for q in range(4):
        p.append(part(s.arc(0, 0, 30.8, 31.5, q * 90, q * 90 + 90, 12), 16.5, 19.0))
    for b in cols:
        a, o = 31.0 * math.cos(math.radians(b)), 31.0 * math.sin(math.radians(b))
        p.append(part(s.circle(a, o, 0.7, 6), 16.5, 19.8))
    # The dome: a low drum on the roof terrace, the ribbed dome, the gilt finial.
    p.append(part(s.circle(0, 0, 15.2, 36), 16.5, 17.5))
    p.append(part(s.circle(0, 0, 14.5, 36), 17.5, 29.0, 11.5, 'dome'))
    p.append(part(s.circle(0, 0, 0.6, 8), 29.0, 33.0, 4.0, 'cone'))
    return {
        'o': [s.circle(0, 0, 36.8, 48)],
        'p': p,
        'v': 310,
        'g': [
            '.....#.....',
            '....###....',
            '..#######..',
            '.#########.',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
        ],
    }
