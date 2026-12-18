"""Semperoper, Dresden (Gottfried Semper, built 1871 to 1878 under Manfred Semper; burnt 1945, rebuilt 1977 to 1985 under
Wolfgang Haensch).

OpenStreetMap maps the opera house well in plan (assets/buildings, relation and parts around the Theaterplatz): the
stage house, the half-round auditorium, the curved foyer, the two side wings and the two low side porches, at believable
flat heights (stage house 38.5 m, auditorium 27.5 m, foyer 17.5 m, wings 19 m). Here the plan is kept, made symmetric
about the building's axis, and redrawn from those positions; what the photographs show is added: the stage house's
gabled roof with its pediments facing front and back (the ridge runs from the Theaterplatz to the back, across the
house's longer side), the shallow cone of the auditorium roof rising to it, the copper roofs of the side wings, and the
entrance pavilion (the exedra) standing above the foyer with Schilling's panther quadriga on top. Sources: Wikipedia
(de, en) for dates; an old handbook (via a web search) gives the stage 28.25 m wide, 21 m deep and 33 m high to the fly
floor, which sets the stage house's eaves at 33 m; a balloon view from the south-east (Commons, 2003) and the front
from the Theaterplatz (Commons, 2013). The stage ridge (38.5 m) and the other heights are OpenStreetMap's; the
pediment (5.5 m), the auditorium roof, the pavilion (24 m) and quadriga (to 30.5 m), the wing roofs and the porches (9 m)
are estimated from the photographs.

`along` runs east-north-east along the front (bearing 57), measured from the building's axis; `out` runs
south-south-east, towards the Theaterplatz, from the line where the stage house meets the auditorium. The curved front
reaches out = 39, the entrance pavilion out = 45.4; the rear stage ends at out = -44.
"""
import math


def draw(h):
    s0 = h.site(57)
    a0 = -4.4                      # the axis lies 4.4 m along from the pin
    lon, lat = s0.at(a0, 0)
    s = h.site(57, lat, lon)
    part = h.part

    def foyer_arc(a):              # the curved front: a circle through the front corners and the middle
        return 6.06 + math.sqrt(32.9 ** 2 - a * a)

    def hall_arc(a):               # the auditorium wall, a flatter segment on straight sides
        return 4.77 + math.sqrt(29.03 ** 2 - a * a)

    def arc(f, a_from, a_to, n=12):
        return [(a_from + (a_to - a_from) * i / n, f(a_from + (a_to - a_from) * i / n)) for i in range(n + 1)]

    # The ground covered: rear stage, wings, porches, curved foyer and the entrance pavilion.
    half = ([(16.35, -44), (16.35, -35.5), (32.7, -35.5), (32.7, -0.5), (41, -0.5), (41, 24.9), (32.6, 24.9),
             (32.6, 28.4)] + arc(foyer_arc, 24.3, 5.8, 8) + [(5.8, 45.4)])
    outline = half + [(-a, o) for a, o in reversed(half)]
    o = [s.ring(outline)]

    p = []
    # Stage house: eaves at 33 m (the fly floor), the ridge at 38.5 m, running front to back.
    p.append([[s.box(-16.35, 16.35, -24.5, 3.8)], 0, 38.5, 5.5, 'gabled', None, 1])
    # Rear stage behind it.
    p.append(part(s.box(-16.35, 16.35, -44, -24.5), 0, 25.0))
    # The two side wings, under low copper roofs.
    for sg in (1, -1):
        p.append(part(s.box(sg * 16.0, sg * 32.7, -35.5, 0), 0, 20.5, 2.5, 'hipped'))
    # The low side porches with terraces on top.
    for sg in (1, -1):
        p.append(part(s.box(sg * 32.6, sg * 41.0, -0.5, 24.9), 0, 9.0))
    # The foyer: two storeys round the front, on its curved plan.
    fhalf = [(32.6, -0.5), (32.6, 28.4)] + arc(foyer_arc, 24.3, 0, 10)
    p.append(part(s.ring(fhalf + [(-a, q) for a, q in reversed(fhalf[:-1])]), 0, 17.5))
    # The auditorium rises above it, and its roof climbs in a shallow cone to the stage house.
    hhalf = [(19.8, 0), (19.8, 26.0)] + arc(hall_arc, 19.8, 0, 10)
    hall = hhalf + [(-a, q) for a, q in reversed(hhalf[:-1])]
    p.append(part(s.ring(hall), 0, 27.5))
    for k, (f, lo, hi) in enumerate(((0.72, 27.5, 29.3), (0.45, 29.3, 31.1), (0.2, 31.1, 32.6))):
        p.append(part(s.ring([(a * f, 3.8 + (q - 3.8) * f) for a, q in hall]), lo, hi))
    # The entrance pavilion (the exedra) on the axis, and the quadriga on its top.
    p.append(part(s.box(-5.8, 5.8, 33.0, 45.4), 0, 24.0))
    p.append(part(s.box(-3.0, 3.0, 39.5, 44.5), 24.0, 26.5))
    p.append(part(s.box(-1.6, 1.6, 40.5, 43.5), 26.5, 30.5))

    # Its mark: the front from the Theaterplatz, the pediment over the auditorium, the quadriga on the pavilion.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..##.#.##..',
            '..#######..',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Theaterplatz, looking north-north-west at the curved front.
    return {'o': o, 'p': p, 'v': 327, 'g': mark}
