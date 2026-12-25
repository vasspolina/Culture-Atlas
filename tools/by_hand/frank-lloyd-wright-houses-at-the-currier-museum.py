"""Frank Lloyd Wright's two Usonian houses on Heather Street, Manchester, New Hampshire, run by the Currier Museum of Art.
Both are drawn: the Isadore and Lucille Zimmerman House, 223 Heather Street (designed 1950, built 1951-52), and the
Toufic and Mildred Kalil House, 117 Heather Street (1955-57; a Usonian Automatic of concrete block). The museum itself,
2.8 km south at 150 Ash Street, is drawn in currier-museum-of-art.py, which leaves both houses out.

Zimmerman House: one storey of red brick under one long, low gabled roof of tiles. The ridge runs the whole length; on
the garden side the roof comes further down over the garden room, a second gable turns out toward the garden, a strip of
clerestory windows is raised beside the ridge and the brick chimney stands at its end. The east end is an open carport.
Kalil House: flat roofs at one level over the living block (south-west) and the bedroom wing (north-east), a lower flat
roof over the entry and the open carport (north-west, toward the street), and a square block with clerestory windows
standing above the roofs over the kitchen, with the chimney in it.

Sources. Plans: OpenStreetMap ways 871561813 (Zimmerman) and 871561810 (Kalil), traced along the roof edges; they stand
at the coordinates English Wikipedia gives for the houses and line up with the Esri satellite view, which also places
the Zimmerman chimney and the raised block of the Kalil House. Photographs, Zimmerman: the street front and the garden
side in the National Register file 79003790 (its text: one long, low "floating" gable roof with deep overhangs, a two-car carport), and the
street front on Wikimedia Commons (ManchesterNH_ZimmermanHouse.jpg). Photographs, Kalil: the forecourt, the garden side
and the bedroom end, with Wright's plan, on designboom (16 October 2025), and the entry on Wikimedia Commons
(Kalil_House_entryway.jpg). The plan names the wings and gives the piers under the carport roof.

Heights: no figure is published. The Kalil House is counted in its blocks against the doors in the photographs: roofs
3.3 m, carport 2.7 m, raised block 4.6 m. The Zimmerman House is judged from its doors and the pitch in the photographs:
eaves 2.4 m, ridge 4 m, chimney 4.9 m. Still estimated: all of these to within about half a metre, the exact line of
the Zimmerman ridge and clerestory (under trees from above) and the wall that carries its carport. The deep roof
overhangs are drawn solid down to the ground. The shed on the Kalil lot is left out.

Each house has its own frame at its first mapped corner, turned to its walls. Zimmerman: `along` runs west-north-west
(bearing 301.2), `out` north-north-east; the street eave is out = 0. Kalil: `along` runs north-east (bearing 51.8), `out`
south-east; the bedroom wing lies along, the carport runs out to the north-west (out below 0).
"""


def draw(h):
    part = h.part
    p = []

    def pitched(ring, base, top, roof, shape, toward=None):
        p.append(part(ring, base, top, roof, shape))
        p[-1][5] = toward

    # Zimmerman House.
    street, garden = 31.2, 211.2    # the ways its two roof slopes fall
    z = h.site(301.2, 43.0217075, -71.462596)
    # The street slope over the full length: open carport at the east end, then the house.
    pitched(z.box(0, 11.3, -3.3, 0), 2.2, 4.0, 1.6, 'skillion', street)
    pitched(z.box(11.3, 32.4, -3.3, 0), 0, 4.0, 1.6, 'skillion', street)
    pitched(z.box(32.4, 35.3, -3.3, -1.2), 0, 4.0, 1.0, 'skillion', street)
    # The garden slope: carport, garden room (deeper), bedrooms.
    pitched(z.box(0, 11.3, -6.6, -3.3), 2.2, 4.0, 1.6, 'skillion', garden)
    pitched(z.box(11.3, 27.3, -9.9, -3.3), 0, 4.0, 1.8, 'skillion', garden)
    pitched(z.box(27.3, 35.3, -6.9, -3.3), 0, 4.0, 1.6, 'skillion', garden)
    p.append(part(z.box(0.8, 2.4, -5.6, -1.0), 0, 2.4))         # the brick wall that carries the carport roof
    pitched(z.box(11.3, 19.3, -12.8, -3.3), 0, 3.9, 1.5, 'gabled')     # the gable turned to the garden
    p.append(part(z.box(15.0, 24.6, -5.4, -3.4), 3.0, 4.2))     # the clerestory beside the ridge
    p.append(part(z.box(24.6, 26.4, -3.9, -2.4), 0, 4.9))       # the chimney

    # Kalil House.
    k = h.site(51.8, 43.0215216, -71.4652367)
    p.append(part(k.ring([(-21.1, -0.6), (-18.8, -0.6), (-18.8, -2.4), (-14.9, -2.4), (-14.9, -0.6), (-10.5, -0.6),
                          (-10.5, 5.9), (-11.8, 5.9), (-11.8, 9.6), (-21.1, 9.6)]), 0, 3.3))    # living block, study
    p.append(part(k.ring([(-10.5, 0), (0, 0), (0, 4.95), (-5.5, 4.95), (-5.5, 5.9), (-10.5, 5.9)]), 0, 3.3))   # bedrooms
    p.append(part(k.box(-15.7, -11.2, 0.3, 5.9), 3.3, 4.6))     # the raised block over the kitchen
    p.append(part(k.box(-15.4, -14.0, 1.6, 3.0), 4.6, 5.0))     # the chimney
    p.append(part(k.box(-14.9, -9.1, -13.2, -2.4), 2.3, 2.7))   # the roof of the entry and the carport
    p.append(part(k.box(-14.9, -10.5, -2.4, -0.6), 0, 2.7))     # the entry
    p.append(part(k.box(-13.6, -10.4, -12.7, -11.2), 0, 2.3))   # the store at the far end
    p.append(part(k.box(-13.2, -11.2, -6.6, -5.6), 0, 2.3))     # the pier between carport and entry

    outline_z = z.ring([(0, 0), (0, -6.6), (11.3, -6.6), (11.3, -12.8), (19.3, -12.8), (19.3, -9.9), (27.3, -9.9),
                        (27.3, -6.9), (35.3, -6.9), (35.3, -1.2), (32.4, -1.2), (32.4, 0)])
    outline_k = k.ring([(0, 0), (0, 4.95), (-5.5, 4.95), (-5.5, 5.9), (-11.8, 5.9), (-11.8, 9.6), (-21.1, 9.6),
                        (-21.1, -0.6), (-18.8, -0.6), (-18.8, -2.4), (-14.9, -2.4), (-14.9, -13.2), (-9.1, -13.2),
                        (-9.1, -2.4), (-10.5, -2.4), (-10.5, 0)])
    # Its mark: the garden side of the Zimmerman House, the long roof, the chimney and the gable toward the garden.
    mark = ['...#.......',
            '...#.......',
            '..#####....',
            '###########',
            '######.####',
            '#.#.#...#.#',
            '#.#.#.#.#.#',
            '#########.#']
    # Seen from the south-south-west, across the garden of the Zimmerman House.
    return {'o': [outline_z, outline_k], 'p': p, 'v': 20, 'g': mark}
