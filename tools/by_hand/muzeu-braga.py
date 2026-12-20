"""Muzeu, Pensamento e Arte Contemporanea dst, Praca do Municipio 62, Braga (the former Tribunal Judicial de Braga;
conversion by Jose Carvalho Araujo, begun 2021, opened 25 April 2026).

The building is the Vilhena Coutinho family's town palace, designed between 1773 and 1784 (museum's building page),
bought by the city in 1873 for the courts. Carlos Amarante remade its front on the Praca do Municipio, and Moura
Coutinho added an annex on the north side. It runs through the block: a narrow front of five arched bays on the Praca
do Municipio (the entrance, with Jose Pedro Croft's work on its doors) and a long palace front of eight bays with a
central pediment on the Praca Conde de Agrolongo side to the north-west (the exit). The conversion put a terracotta-tiled
crown on the whole roof, carrying the MUZEU letters on the north-west front; the top floor is the auditorium, glazed
toward the Praca do Municipio. The dst group owns the whole building, so it is drawn whole.

Sources: muzeu.com/en/building (history, renders of both fronts and of the site from above); Euronews, 21 Sept 2026,
photographs by Hugo Delgado (the north-west front, straight on, with the crown) and Manuel R. Costa (the arcade);
Renascenca, 24 April 2026 (five floors, four of galleries, auditorium at the top, the middle floor joining the two
squares); The Art Newspaper (about 3,000 sq m of galleries); OpenStreetMap (the museum is a point only: the palace's
footprint is an unmapped gap between buildings 473734210 and 473734215, and way 473734216, tagged as apartments, lies
under its north-east end); Esri World Imagery (taken during the works: a crane stands beside it; one large hipped roof
over the plot). No published dimensions or heights were found. Estimated: the plot from the OpenStreetMap neighbours
and the aerial (front 15.6 m, palace front 30 m, depth 46.5 m); the cornices (12.5 m on the square, 13 m on the
palace front) and the crown's top (17 m) scaled from the photographs by the facade widths; the auditorium box over the
front wing (18 m) from the render. The ground is treated as level, though the two squares may differ.

Frame: h.site(61) at the front's west corner on the Praca do Municipio: `along` runs east-north-east along both
fronts, `out` runs south-east, so the building lies at negative `out` (the palace front at out -46.5).
"""

LAT, LON = 41.5512699, -8.4283119   # west corner of the Praca do Municipio front (the east corner of way 473734210)

FRONT_W = 15.6      # Praca do Municipio front, between ways 473734210 and 473734215
PAL_A0, PAL_A1 = 0.0, 30.0          # palace front on the Praca Conde de Agrolongo side
BACK, PAL_IN = -46.5, -21.0         # palace front line; inner edge of the palace body


def draw(h):
    s = h.site(61, LAT, LON)
    part = h.part
    p = []
    # Palace body: three storeys under a stone cornice.
    p.append(part(s.box(PAL_A0, PAL_A1, BACK, PAL_IN), 0, 13.0))
    # Front wing to the Praca do Municipio: arcade, piano nobile, attic storey and a flat parapet band.
    p.append(part(s.box(0, FRONT_W, PAL_IN, 0), 0, 12.5))
    p.append(part(s.box(0, FRONT_W, -1.0, 0), 12.5, 14.0))
    # The pediment over the middle bay of the palace front.
    p.append(part(s.box(12.0, 18.0, BACK - 0.5, BACK + 1.0), 12.0, 14.8, 2.0, 'gabled'))
    # The tiled crown over the palace body, its face nearly flush with the front.
    p.append(part(s.box(PAL_A0 + 0.6, PAL_A1 - 0.6, BACK + 0.6, PAL_IN), 13.0, 17.0))
    # The crown carried over the front wing, set back from the square.
    p.append(part(s.box(0.6, FRONT_W - 0.6, PAL_IN, -3.0), 12.5, 17.0))
    # The auditorium box, glazed toward the Praca do Municipio.
    p.append(part(s.box(1.2, FRONT_W - 1.2, -20.0, -3.0), 17.0, 18.0))
    o = [s.ring([(0, 0), (FRONT_W, 0), (FRONT_W, PAL_IN), (PAL_A1, PAL_IN), (PAL_A1, BACK), (PAL_A0, BACK)])]
    # Its mark: the palace front, eight bays and a pediment, under the tall tiled crown.
    mark = ['###########',
            '###########',
            '###########',
            '....###....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Praca Conde de Agrolongo side, looking south-east at the palace front and its crown.
    return {'o': o, 'p': p, 'v': 151, 'g': mark}
