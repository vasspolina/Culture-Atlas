"""Kramskoi Voronezh Regional Art Museum, prospekt Revolyutsii 18/1, Voronezh: the palace built in 1777-1779 by the
provincial architect N. N. Ievsky for governor I. A. Potapov (the "Voronezh palace"), burnt in the war and restored in
1952-1953 under G. V. Zdzechovsky; the museum has been here since 1947. In 1984 an exhibition hall was added behind
the north part of the palace, in the courtyard.

Sources: OpenStreetMap way 100404603 (the palace, 18/1, 3 levels, start_date 1777-1779) and way 38989295 (18B, 2
levels, tagged as the museum: the 1984 hall), both used here as mapped. The palace's mapped outline is a front block
with two short rear wings round a shallow courtyard notch, which the hall closes on the north; the museum node 2742304082 stands inside the
palace. Russian Wikipedia and the museum's own pages for the dates and the 1984 hall. Photograph seen: Wikimedia
Commons "Революции пр.18 ii.jpg" (the long front and the south end from the south-east): a rusticated ground floor,
two upper floors under a giant Corinthian order, a colonnade across the middle of the long front with a stepped attic
over it, paired columns at the corners with raised blocks over the cornice, the roof barely visible behind the
cornice. Published: the dates, the levels (OSM). Estimated from the photograph: cornice 15.5 m, the corner blocks
16.8 m, the central attic 17.8 m and 18.6 m, a low hipped roof to 18 m, the colonnade's 1 m projection; the 1984 hall
9 m (two levels, no photograph of it seen).

Frame: h.site(24.5) at the palace's south-east corner on the avenue: `along` runs north-north-east along the front on
prospekt Revolyutsii (34.5 m long), `out` runs east-south-east, toward the avenue, so the palace lies at out 0 to
about -23.4 m.
"""

LAT, LON = 51.6736664, 39.2098411

PALACE = [[39.2097746, 51.673942], [39.2096862, 51.6739667], [39.2097113, 51.6740012], [39.2097374, 51.6740371],
          [39.2100475, 51.6739504], [39.2098411, 51.6736664], [39.2095316, 51.6737529], [39.2095762, 51.6738143],
          [39.209664, 51.6737898], [39.2097746, 51.673942]]
HALL = [[39.209297, 51.6742015], [39.2096164, 51.6741093], [39.209593, 51.6740783], [39.2097374, 51.6740371],
        [39.2097113, 51.6740012], [39.2095668, 51.6740429], [39.2093899, 51.6738073], [39.2090703, 51.6738995],
        [39.209297, 51.6742015]]

L, D = 34.5, 23.4          # front length, depth
CORNICE = 15.5


def draw(h):
    s = h.site(24.5, LAT, LON)
    part = h.part
    p = []
    # The palace body to the cornice, on the mapped outline (the rear has a shallow notch).
    p.append(part(PALACE, 0, CORNICE))
    # Low hipped roof behind the cornice over the front block; the two short rear wings round the courtyard notch
    # (along 7.4 to 26, out -16.8 to -23.5) keep a low roof of their own.
    p.append(part(s.box(1.2, L - 1.2, -15.6, -1.2), CORNICE, 18.0, 2.5, 'hipped'))
    for a0, a1 in ((1.2, 6.2), (L - 7.4, L - 1.2)):
        p.append(part(s.box(a0, a1, -D + 1.2, -15.6), CORNICE, 17.0, 1.5, 'hipped'))
    # Corner blocks with paired columns: slightly proud of both faces, raised above the cornice.
    for a0, a1 in ((-0.4, 5.6), (L - 5.6, L + 0.4)):
        for o0, o1 in ((-5.0, 0.4), (-D - 0.4, -D + 5.0)):
            p.append(part(s.box(a0, a1, o0, o1), 0, 16.8))
    # The colonnade across the middle of the front, standing on the rusticated base, and its stepped attic.
    mid = L / 2
    p.append(part(s.box(mid - 8.0, mid + 8.0, -1.0, 1.0), 0, CORNICE + 0.3))
    p.append(part(s.box(mid - 7.0, mid + 7.0, -2.0, 0.6), CORNICE, 17.8))
    p.append(part(s.box(mid - 3.2, mid + 3.2, -2.0, 0.4), 17.8, 18.6))
    # The 1984 exhibition hall in the courtyard behind the north part.
    p.append(part(HALL, 0, 9.0))
    mark = ['.....#.....',
            '#..#####..#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # The front faces east-south-east (bearing ~114): the camera looks west-north-west at it.
    return {'o': [PALACE, HALL], 'p': p, 'v': 294, 'g': mark}
