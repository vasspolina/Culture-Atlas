"""Museo Sorolla, Paseo del General Martinez Campos 37, Madrid: Joaquin Sorolla's house and studios (Enrique Maria
Repulles y Vargas with Sorolla, built 1910-1911, finished by 1919; a museum since 1932).

The house stands at the back of a walled garden on the north side of the Paseo: an ochre block with an arcaded porch
on the garden front (south) carrying a balustraded terrace, two floors above it, the top one lit by a row of small
round-arched windows, and a half-round bay on the east side toward the garden. Behind it a lower wing of studios,
with glazed roof lights, runs east along the back of the plot. The garden lies south and east of the house and is
not drawn. The Nieto Sobejano extension in the former car workshop on Calle Zurbano (opened October 2026) is a
separate building on another parcel and is not drawn here; the house itself is closed for restoration, not rebuilt.

Sources: OpenStreetMap does not map the house (its museum node, 1719813601, stands on it, between two unrelated
blocks). The plan is the Spanish Catastro's INSPIRE building parts for parcel 1365513VK4716E (eleven parts with the
number of floors above ground), which match the PNOA orthophoto (IGN, 0.1 m) to about half a metre. Photographs seen:
Wikimedia Commons "Museo Sorolla (Madrid) 01" (garden front from the street), "Museo Sorolla 02" (the porch and the
arcaded top floor), "Museo Sorolla 1" and "Sorolla House (52738815055)" (the porch). Published: the floors (Catastro;
Wikipedia: semi-basement, main floor with the three studios, first floor, second floor). Estimated: every height, from
the floor counts and the photographs: semi-basement plus tall studio floor about 6.5 m, 15 m to the cornice for four
floors, 11 m for the three-floor middle, 8 m for the studio wing; roof lights from the orthophoto.

Frame: h.site(0) at the pin: `along` runs north, `out` runs east, in metres. The rings below are written (east, north).
"""

# Catastro building parts, (east, north) metres from the pin, with the height drawn for each.
FRONT = [(-8.4, -2.0), (7.4, -1.6), (7.2, 4.0), (-8.3, 3.7)]            # garden front, 4 floors, arcaded top floor
WEST = [(-8.3, 3.7), (-4.7, 3.8), (-4.9, 10.8), (-8.1, 10.7)]           # west range, 4 floors
MIDDLE = [(-4.7, 3.8), (7.2, 4.2), (6.9, 11.2), (-4.9, 10.8)]           # 3 floors round the top-lit hall
LANTERN = [(-2.8, 5.9), (4.7, 6.1), (4.6, 9.1), (-3.0, 8.9)]            # roof light over the hall
TOWER = [(2.0, 11.0), (6.9, 11.2), (6.8, 18.3), (1.8, 18.1)]            # north-east block, 4 floors
PORCH = [(-8.5, -4.5), (7.5, -3.9), (7.4, -1.6), (-8.4, -2.0)]          # arcaded porch under the terrace, 2 floors
BAY = [(7.2, 4.2), (6.9, 11.2), (7.3, 11.2), (7.6, 11.1), (8.0, 11.1), (8.3, 11.0), (8.6, 10.9), (8.9, 10.7),
       (9.2, 10.6), (9.5, 10.4), (9.7, 10.1), (9.9, 9.8), (10.2, 9.6), (10.3, 9.2), (10.5, 9.0), (10.6, 8.7),
       (10.7, 8.3), (10.8, 8.0), (10.8, 7.7), (10.8, 7.3), (10.8, 7.0), (10.8, 6.7), (10.7, 6.3), (10.6, 6.0),
       (10.4, 5.7), (10.3, 5.3), (10.1, 5.1), (9.9, 4.8), (9.7, 4.6), (9.4, 4.3), (9.2, 4.1), (8.8, 4.0), (8.6, 3.8),
       (8.2, 3.7), (7.9, 3.6), (7.5, 3.6), (7.2, 3.6)]                    # half-round bay to the garden, 2 floors
PASSAGE = [(-8.1, 10.7), (-5.7, 10.8), (-5.5, 17.9), (-8.0, 17.8)]      # 1 floor, west of the small patio
STUDIOS = [(-8.0, 17.8), (-5.5, 17.9), (1.8, 18.1), (6.8, 18.3), (19.7, 18.7), (19.8, 15.4), (23.6, 15.5),
           (23.4, 20.9), (23.2, 26.0), (23.0, 29.5), (2.9, 28.9), (-0.6, 28.8), (-0.6, 26.8), (-3.5, 26.7),
           (-3.6, 28.7), (-7.7, 28.6), (-7.9, 21.0)]                     # studio wing along the back, 2 floors
SHED = [(-3.5, 26.7), (-0.6, 26.8), (-0.6, 28.8), (-3.6, 28.7)]         # 1 floor
# Glazed roof lights on the studio wing, (west, east, south, north), from the orthophoto.
LIGHTS = [(-4.0, 2.0, 19.5, 24.5), (7.0, 11.0, 20.0, 25.0), (14.0, 20.0, 21.5, 25.5)]


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    p = [
        part(ring(FRONT), 0, 16.5, 1.5, 'hipped'),
        part(ring(WEST), 0, 15),
        part(ring(MIDDLE), 0, 11),
        part(ring(LANTERN), 11, 12.6, 1.2, 'hipped'),
        part(ring(TOWER), 0, 16.2, 1.2, 'hipped'),
        part(ring(PORCH), 0, 6.5),
        part(ring(BAY), 0, 6.5),
        part(ring(PASSAGE), 0, 4),
        part(ring(STUDIOS), 0, 8),
        part(ring(SHED), 0, 4),
    ]
    for w, e, so, no in LIGHTS:
        p.append(part(s.box(so, no, w, e), 8, 9.3, 1.3, 'gabled'))
    outline = [ring([(-8.4, -2.0), (-8.1, 10.7), (-8.0, 17.8), (-7.9, 21.0), (-7.7, 28.6), (2.9, 28.9), (23.0, 29.5),
                     (23.6, 15.5), (19.8, 15.4), (19.7, 18.7), (6.8, 18.3)] + BAY[1:] + [(7.4, -1.6), (7.5, -3.9),
                    (-8.5, -4.5)])]
    return {
        'o': outline,
        'p': p,
        'v': 340,
        'g': [
            '...........',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#########.',
            '.##.#.#.##.',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########',
        ],
    }
