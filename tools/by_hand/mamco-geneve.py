"""MAMCO Genève, in the Bâtiment d'art contemporain (BAC), Rue des Vieux-Grenadiers 10, Geneva: the former factory of
the Société genevoise d'instruments de physique (SIP), bought by the City of Geneva in 1989; MAMCO opened there in
1994. It shares the building with the Centre d'Art Contemporain Genève and the Centre de la photographie. The building
is being renovated (Kuehn Malvezzi with CCHE, works from March 2025, due back in 2029); the work keeps the volumes
(a later floor slab in the entrance hall comes out, solar panels go on the roof), so the building is drawn as it stands.

Two joined factory blocks along the east side of Rue des Bains, between Rue des Vieux-Grenadiers and Rue Gourgas: the
south block on the corner of Rue des Vieux-Grenadiers (federal building register: Rue des Bains 28, 629 m2), and the
longer north block reaching Rue Gourgas (register: Rue des Bains 34 / Rue Gourgas 7, 1097 m2, five storeys, built
1939; an assembly hall by the engineer Edmond Pingeon, raised in 1966). Both are concrete-framed, flat-roofed, five
levels with a double-height ground floor, and stand to one height.

Sources: OpenStreetMap's outlines (way 181353204, "Batiment d'Art Contemporain", 5 levels; way 81631175, the north
block), which fit the swisstopo SWISSIMAGE aerial views of 2019 and 2022 (the 2026 view shows the roof stripped for
the works); the register figures above; the photograph of the south-west corner on Wikimedia Commons ("CAC
Geneva.JPG", 2007: ground floor with mezzanine row of windows, then three storeys, a thin parapet, flat roof); the City
of Geneva's renovation page. Published: the storey count, floor areas and dates. Estimated: the height (about 21 m to
the parapet, from the storeys in the photograph), and the rooftop structures read off the aerial views: a long raised
skylight roof on the north block, a stair and lift housing at the north end of the south block, and three sawtooth
skylights across the south block.

The frame is set at the pin with bearing 17.7: `along` runs north-north-east up Rue des Bains, from the Rue des
Vieux-Grenadiers front (along -25.4) to Rue Gourgas (59.9); `out` runs east-south-east, the Rue des Bains front at
out -15.7, the back towards the old SIP courtyard at out 4.2 to 5.1. In metres.
"""


def draw(h):
    s = h.site(17.7)
    part = h.part
    top = 21.0
    p = []

    # The south block, on Rue des Vieux-Grenadiers (OpenStreetMap's way 181353204).
    south = s.ring([(-25.4, -15.7), (5.15, -15.8), (5.0, 4.2), (0.0, 4.2), (0.1, 5.1), (-24.8, 5.1)])
    p.append(part(south, 0, top))
    # The north block, to Rue Gourgas (way 81631175).
    north = s.ring([(5.15, -15.8), (59.9, -15.7), (60.0, 4.2), (5.0, 4.2)])
    p.append(part(north, 0, top))

    # Rooftop: a long raised skylight roof on the north block...
    p.append(part(s.box(14.0, 43.5, -10.0, -1.5), top, top + 3.0, 2.0, 'gabled'))
    # ...a stair and lift housing at the north end of the south block...
    p.append(part(s.box(-2.0, 4.0, -9.0, -1.0), top, top + 3.2))
    # ...and three sawtooth skylights across the south block.
    for a0, a1 in ((-8.5, -5.0), (-13.5, -10.5), (-20.0, -16.0)):
        p.append(part(s.box(a0, a1, -7.7, 2.3), top, top + 1.8, 1.8, 'skillion'))

    o = [s.ring([(-25.4, -15.7), (59.9, -15.7), (60.0, 4.2), (0.0, 4.2), (0.1, 5.1), (-24.8, 5.1)])]
    g = ['###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########']
    # The south-west corner, as in the photographs: looking north-east past Rue des Bains and Rue des Vieux-Grenadiers.
    return {'o': o, 'p': p, 'v': 40, 'g': g}
