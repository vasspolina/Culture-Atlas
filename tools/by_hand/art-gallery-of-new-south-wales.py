"""Art Gallery of New South Wales, Sydney: the South Building, Naala Nura (Walter Liberty Vernon, 1896 to 1909;
Captain Cook Wing, Andrew Andersons for the Government Architect, 1972; Bicentennial extension, 1988).

There is no mapped file for this record. OpenStreetMap outlines the South Building well (way 1265404796, "Naala Nura",
3 levels, no height), and the pin stands on it, about 20 m east of the outline's middle; that outline is kept here as
`o`. The North Building (Naala Badu, SANAA, 2022) stands apart, across the Cahill Expressway, and is not drawn.

Sources: the State Heritage Register entry and Wikipedia (a central portico of six fluted Ionic columns under a
pediment, a semicircular bay at each end of the front, four top-lit halls of 100 by 30 feet; the 1988 wing built down
the slope to the east, much of it below the entrance level, with pyramid skylights and a rooftop sculpture garden);
photographs on Wikimedia Commons (the portico; the south-west side with eight columns in antis on a rusticated base;
the east side from Woolloomooloo, the 1988 wing stepping down under the Vernon roofs); Esri satellite imagery for the
roofs (four long skylit court roofs in the south-west wing, the round domed bays at the two front corners, the flat
dark roof of the 1972 wing, a low hipped roof and a terrace of small skylights on the 1988 wing).

No heights are published. Estimated from the photographs, measured from the forecourt: Vernon walls 15 m to the attic,
court lanterns 17.5 m, portico entablature 15.5 m and pediment apex 19 m, corner bays 15 m with glazed domes to 18 m;
the 1972 wing 14.5 m; the 1988 wing 12 to 14 m, and its skylit terrace 8 m. The ground falls about 10 m to the east, so
the 1988 wing stands taller than this from Woolloomooloo. Plan positions are from the OpenStreetMap outline and the
satellite image.

`along` runs north-east along the front (bearing 41.6), `out` runs south-east, from the front into the building.
The front with the portico faces north-west, onto Art Gallery Road and the Domain.
"""

OUTLINE = [[151.2177583, -33.8685314], [151.2176446, -33.8686377], [151.2177508, -33.868716],
           [151.2176809, -33.8687814], [151.2179212, -33.8689586], [151.2178928, -33.8689852],
           [151.2180017, -33.8690655], [151.2179517, -33.8691123], [151.2175862, -33.869454],
           [151.2172396, -33.8691985], [151.2174204, -33.8690285], [151.2173583, -33.8689868],
           [151.2173086, -33.8689535], [151.2170066, -33.8692439], [151.2165964, -33.8689415],
           [151.2166773, -33.8688659], [151.216722, -33.8688989], [151.2169413, -33.8686939],
           [151.2168657, -33.8686381], [151.2168864, -33.8686188], [151.2169372, -33.8685712],
           [151.2169789, -33.8685322], [151.2169989, -33.8685135], [151.2170699, -33.8685659],
           [151.2173132, -33.8683385], [151.2172644, -33.8683025], [151.2173329, -33.8682384],
           [151.2175495, -33.8683876], [151.2177583, -33.8685314]]


def draw(h):
    s = h.site(41.6)
    part = h.part
    p = []
    # Vernon's building: the south-west wing over the four top-lit halls, and the front range north-east of the portico.
    p.append(part(s.box(-78.1, -36.4, -26.9, 18.0), 0, 15.0))
    p.append(part(s.box(-36.4, 16.0, -27.4, -10.0), 0, 15.0))
    p.append(part(s.box(16.0, 26.8, -28.0, 17.6), 0, 15.0))
    # The long skylit roofs of the halls, and the one over the front galleries.
    for o0 in (-21.0, -12.0, -3.0, 6.0):
        p.append(part(s.box(-74.0, -40.0, o0, o0 + 7.0), 15.0, 17.5, 2.5, 'gabled'))
    p.append(part(s.box(-12.0, 13.0, -24.5, -18.5), 15.0, 17.0, 2.0, 'gabled'))
    # The portico: six columns and their entablature, the pediment roof running back over the oval vestibule.
    p.append(part(s.box(-36.4, -17.8, -36.2, -27.0), 0, 15.5))
    p.append(part(s.box(-36.4, -17.8, -36.2, -12.0), 15.5, 19.0, 3.5, 'gabled'))
    # The semicircular bays at the two ends of the front, each under a glazed dome.
    for a, o in ((-72.5, -27.5), (20.8, -28.3)):
        p.append(part(s.circle(a, o, 5.4, 24), 0, 15.0))
        p.append(part(s.circle(a, o, 3.6, 24), 15.0, 18.0, 3.0, 'dome'))
    # The Captain Cook Wing behind the front range, flat-roofed.
    p.append(part(s.box(-36.4, 16.0, -10.0, 17.7), 0, 14.5))
    # The Bicentennial extension down the slope to the east: a long range on the Vernon wing's back, the large
    # gallery under a low hipped roof, and the terrace of pyramid skylights over the galleries below.
    p.append(part(s.box(-35.2, 11.5, 17.7, 30.8), 0, 12.0))
    p.append(part(s.box(-60.1, -30.0, 31.0, 40.0), 0, 12.0))
    p.append(part(s.box(-60.1, -30.0, 40.0, 73.9), 0, 14.0, 2.5, 'hipped'))
    p.append(part(s.ring([(-30.0, 30.8), (1.7, 30.8), (1.7, 60.4), (-2.2, 60.4), (-2.2, 73.9), (-30.0, 73.9)]), 0, 8.0))
    # Its mark: the portico, pediment over six columns.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '...........',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from Art Gallery Road, looking south-east at the portico.
    return {'o': [OUTLINE], 'p': p, 'v': 131.6, 'g': mark}
