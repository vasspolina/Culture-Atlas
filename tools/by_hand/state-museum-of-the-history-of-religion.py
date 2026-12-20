"""State Museum of the History of Religion, Saint Petersburg: the former house of Count S. P. Yaguzhinsky, later the
Postal Department, Pochtamtskaya ulitsa 14 / Pochtamtsky pereulok 5 (an 18th-century house, rebuilt in the 19th
century, A. K. Kavos named for an 1859 rebuilding; restored for the museum 1992 to 2000, open there since 2000).

A perimeter block on the corner of Pochtamtskaya ulitsa and Pochtamtsky pereulok, 98 m along the street, round a
courtyard in its eastern half. OpenStreetMap maps it as one multipolygon (relation 1102507, building=public, no
height, no levels) with the courtyard as an inner ring; the outline is square and believable and is kept here,
simplified to its corners. The museum node (OSM, Wikidata Q4146889) stands inside it. The Post Office's gallery arch
over Pochtamtskaya ulitsa meets the street front at its western end; the arch belongs to the Post Office and is
not drawn.

Sources: OpenStreetMap; ru.wikipedia (the Yaguzhinsky house, restoration dates); Wikimedia Commons photographs
"Muziy SPb 2010 3232.jpg" (the street front: rusticated ground floor with arched windows, two floors of pedimented
windows, a low attic floor of small windows under the cornice, a low metal roof) and "View museum religion.jpg" (the
entrance with its iron canopy, the Post Office arch beyond). No published heights. Estimated from the photographs:
four storeys, cornice at 18.5 m on both street fronts, a pitched metal roof 3 m high. The courtyard wings and the
deep western half are not seen in any photograph used; they are given a cornice of 17 m, an estimate.

`along` runs east-north-east (bearing 59.7) with the front on Pochtamtskaya ulitsa, from the western party wall
(along = -30.5) to Pochtamtsky pereulok (along = 68); `out` runs south-south-east from the street front (out = 0)
into the block, to the rear party wall at out = 38.3 (west) to 44.6 (east). The origin is on the street front, 8.4 m north-west
of the pin, which stands inside the street wing near its western end.
"""

STREET = 18.5     # cornice of the fronts on the street and the lane
YARD = 17.0       # cornice of the courtyard wings and the western half (estimate)
ROOF = 3.0


def rear(a):
    """The rear party wall, which runs slightly askew to the street."""
    return 38.3 + (a + 30.5) * 6.3 / 98.5


def draw(h):
    # Frame: bearing 59.7, origin on the street front 8.4 m north-west of the pin.
    s0 = h.site(59.7)
    lon, lat = s0.at(0, -8.4)
    s = h.site(59.7, lat, lon)
    part = h.part

    W, E = -30.5, 68.0          # western party wall, the lane front
    CW, CE = 11.2, 55.5         # courtyard's west and east walls
    CF, CR = 17.1, 33.4         # courtyard's front and rear walls (from the street)

    outline = s.ring([(W, 0), (E, 0), (E, rear(E)), (W, rear(W))])
    p = []
    # The front on Pochtamtskaya ulitsa, the whole length of the block, with its pitched roof.
    p.append(part(s.box(W, E, 0, CF), 0, STREET + ROOF, ROOF, 'gabled'))
    # The front on Pochtamtsky pereulok, from the street corner to the rear wall.
    p.append(part(s.ring([(CE, CF), (E, CF), (E, rear(E)), (CE, rear(CE))]), 0, STREET + ROOF, ROOF, 'gabled'))
    # The rear courtyard wing.
    p.append(part(s.ring([(CW, CR), (CE, CR), (CE, rear(CE)), (CW, rear(CW))]), 0, YARD + ROOF, ROOF, 'gabled'))
    # The deep western half, behind the street front.
    p.append(part(s.ring([(W, CF), (CW, CF), (CW, rear(CW)), (W, rear(W))]), 0, YARD + ROOF, ROOF, 'hipped'))

    g = ['...........',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########']
    return {'o': [outline], 'p': p, 'v': 150, 'g': g}
