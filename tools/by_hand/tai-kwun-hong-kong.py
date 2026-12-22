"""Tai Kwun, 10 Hollywood Road, Central, Hong Kong: the two new buildings by Herzog & de Meuron (opened 29 May 2018)
in the former Central Police Station, Central Magistracy and Victoria Prison compound.

The record stands for the whole compound, and its pin (OpenStreetMap way 591035975, the arts centre's site) falls in
the middle of it, beside B Hall. The compound's sixteen historic blocks are low (two to four storeys) and are mapped
by OpenStreetMap one by one, so the building view draws them already. What is drawn by hand here are the two new
buildings that stand for Tai Kwun as an art centre: JC Contemporary (the Old Bailey Wing, the gallery, at the west
corner by Old Bailey Street) and JC Cube (the Arbuthnot Wing, the auditorium, on the south-east retaining wall above
Arbuthnot Road). Both are boxes clad in a grid of cast recycled aluminium blocks that float above the granite walls,
JC Cube over the covered Laundry Steps.

Sources: OpenStreetMap ways 148461586 "JC Contemporary" and 148461580 "JC Cube" (both 3 levels, no heights), whose
outlines are used as they are; Herzog & de Meuron's project page (the boxes "float" above the walls; the Laundry Steps
pass under JC Cube); Architectural Record and Dezeen (JC Contemporary: shop and galleries at the entrance level, a
terraced restaurant, a top-floor gallery lit from above; JC Cube: a 200-seat hall); Arup (the hall about 8 m high
with a technical grid over it, column-free galleries hung from perimeter trusses off a concrete core). Estimated:
every height. Each box is drawn from 5 to 6 m above the yard to about 20 to 22 m, over a smaller recessed base (the
glazed entrance floor of JC Contemporary; a core beside the Laundry Steps under JC Cube). No photograph was opened in
this session (Wikimedia Commons refused the requests), so the heights are judged from the published floor uses, not
measured.

Frame: h.site(0) at the pin: `along` runs north, `out` runs east, in metres.
"""

# OpenStreetMap outlines, as (east, north) metres from the pin.
JC_CONTEMPORARY = [(-29.4, -17.1), (-56.8, -5.1), (-61.7, -3.0), (-58.4, 3.0), (-50.0, 18.4), (-19.7, 5.2),
                   (-23.1, -2.9), (-25.0, -7.0)]
JC_CUBE = [(14.4, -37.7), (42.5, -48.4), (42.0, -49.9), (36.9, -63.4), (35.7, -66.5), (9.7, -50.8), (12.3, -43.6)]


def shrink(pts, f):
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    return [(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in pts]


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    p = [
        # JC Contemporary: a recessed glazed entrance floor, then the aluminium box of three gallery levels.
        part(ring(shrink(JC_CONTEMPORARY, 0.8)), 0, 5),
        part(ring(JC_CONTEMPORARY), 5, 20),
        part(ring(shrink(JC_CONTEMPORARY, 0.35)), 20, 21.5),   # rooftop plant and stair head
        # JC Cube: a core beside the Laundry Steps, the box over them holding the hall and its grid.
        part(ring(shrink(JC_CUBE, 0.45)), 0, 6),
        part(ring(JC_CUBE), 6, 22),
    ]
    o = [ring(JC_CONTEMPORARY), ring(JC_CUBE)]
    # Its mark: an aluminium-grid box held up over a granite wall.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...#####...',
            '...#####...',
            '###########',
            '###########']
    # From the parade ground on the north, looking south across the compound to both boxes.
    return {'o': o, 'p': p, 'v': 200, 'g': mark}
