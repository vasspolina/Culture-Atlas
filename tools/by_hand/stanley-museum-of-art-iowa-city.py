"""Stanley Museum of Art, University of Iowa, 160 West Burlington Street, Iowa City (opened 26 August 2022), by BNIM
(Berkebile Nelson Immenschuh McDowell); architect and date from OpenStreetMap.

A large dark brick box carried over a glazed ground floor: its south-east corner hangs over the entrance at the head of broad
steps to the park on the east. Two courts are cut into the top storey, one on Burlington Street and one on the park side, and a
low wing runs on to the north.

No measured heights exist: the open laser scans were flown before the museum was built. The heights are solved from
photographs scaled by the size of the box on two aerials (36.8 by 53.3 m). A straight-on photograph of the south side and
one of the east side give the box the same height (13.9 and 13.8); two views from the north-east corner, solved together,
give 14.3. Measured from the path at the foot of the steps: entrance floor 3.2, underside of the box and top of the low
wing 7.2, floor of the courts 15.4, roof 21.1. All within about .5 m; the plan to about 1 m, since both aerials lean.
Estimated: how deep the entrance porch is (6 m) and the inner ends of the courts. What lies behind the screen of fins on the
north is not seen: only the screen is drawn.
OpenStreetMap (way 123830283) draws one rectangle, the low wing included, less than 1 m off.
Left out: windows, the garden wall on Burlington Street, planting, lamps, railings, the sculpture.
Seen: south, east and north-east sides in photographs, the west side only from the air.

`along` runs east (bearing 90), `out` runs south to Burlington Street.
"""


def draw(h):
    s = h.site(90, 41.65843, -91.53885)
    part, box, ring = h.part, s.box, s.ring
    w, e, n, f = -18.4, 18.4, -22.8, 30.5
    low, floor, under, court, top = -31.5, 3.2, 7.2, 15.4, 21.1
    c, o = 12.4, 16.5          # the entrance porch: its back wall, and where it begins
    p = [
        # Ground floor with the low north wing; the porch is cut out of its corner.
        part(ring([(w, n), (4, n), (4, low), (e, low), (e, o), (c, o), (c, f), (w, f)]), 0, under),
        part(box(c, e, o, f), 0, floor),
        part(box(-15.2, 4, low, low + .4), 0, under),      # the screen of fins
        # The box, and its top storey round the two courts.
        part(box(w, e, n, f), under, court),
        part(ring([(w, n), (e, n), (e, -8.4), (6.2, -8.4), (6.2, -10.4), (-3, -10.4), (-3, -2.4), (e, -2.4), (e, f), (4.5, f), (4.5, 15.5),
                   (-8.5, 15.5), (-8.5, f), (w, f)]), court, top),
        part(box(-1.8, 4.5, 20.8, 26.1), court, 20.8),     # the glazed room in the south court
    ]
    # The entrance steps.
    for i in range(6):
        p.append(part(box(e + i * 1.1, e + (i + 1) * 1.1, 17, 30), 0, round(floor * (6 - i) / 7, 2)))
    outline = ring([(w, n), (-15.2, n), (-15.2, low), (e, low), (e, 17), (25, 17), (25, 30), (e, 30), (e, f), (w, f)])
    # From the park: the box over the glass, the court cut into it, the steps.
    mark = ['#######..##',
            '#######..##',
            '###########',
            '###########',
            '###########',
            '###########',
            '....#.#.#.#',
            '....#.#.#.#',
            '####.......',
            '#####......']
    return {'o': [outline], 'p': p, 'v': 305, 'g': mark}
