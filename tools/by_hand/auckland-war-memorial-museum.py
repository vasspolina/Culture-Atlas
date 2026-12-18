"""Auckland War Memorial Museum, Tamaki Paenga Hira, Auckland Domain (Grierson, Aimer and Draffin, 1929; rear annexe
round a semicircular court, M. K. and R. F. Draffin, late 1950s; Grand Atrium under a copper and glass dome, 2006-07).

OpenStreetMap outlines the whole building well (checked on Esri World Imagery): the neoclassical block facing north
over the Court of Honour and the Cenotaph, the annexe at the back whose curved facade looks south, and the domed court
inside it. It stands the block at one 14 m, with a few parts on top. Sources: the Wikipedia article (materials, dates,
the event centre's 48 m free span), the aerial imagery for the plan, and Wikimedia Commons photographs: "Auckland War
Memorial Museum in 2021.jpg" (north-east corner and portico), "... seen from the Sky Tower.jpg" (north facade with the
dome behind), "Auckland Museum With Rear Round Facade I.jpg" (the curved south facade) and "Auckland Museum New
Dome.jpg". Taken from the mapped parts: the portico's columns at 12 m and the glass ridge over the foyer at 20.9 m.
No overall heights are published; scaled from the Sky Tower photograph (the facade is 88 m wide in the plan): the main
cornice about 15 m, the attic over the portico about 19.5 m, the dome's top about 22.5 m. The rear annexe (16.5 m), its
end blocks, the low dome over the central hall and the entrance canopy's height are estimates from the photographs.
The dome is drawn as the circle the aerial view shows, 24.5 m in radius, centred 30 m south of the pin.
`along` runs east, along the main facade; `out` runs south, from the portico steps (out = -68.5) to the curved rear wall
(out = 62). The pin stands on the building, in the Maori Court.
"""
import math


def draw(h):
    s = h.site(90.0)
    part = h.part
    p = []
    # The 1929 block behind the front range: galleries round the courts, to the main cornice.
    p.append(part(s.box(-39, 39, -43.5, 3), 0, 15.0))
    # The front range, a little wider than the block, and the two raised roofs over its wings.
    p.append(part(s.box(-43.6, 43.6, -61.6, -43.4), 0, 15.5))
    p.append(part(s.box(-37, -18, -56, -48), 15.5, 16.5))
    p.append(part(s.box(19, 36, -56, -49), 15.5, 16.5))
    # The attic over the portico and the Grand Foyer, with the glass ridge on it.
    p.append(part(s.box(-19.1, 19.4, -63.8, -42.5), 15.5, 19.5))
    p.append(part(s.box(-7, 6, -61, -45), 19.5, 20.9, 1.4, 'gabled'))
    # The portico: stylobate, eight Doric columns, entablature.
    p.append(part(s.box(-16, 17, -68.5, -63.5), 0, 1.5))
    for a in (-12.0, -8.2, -4.8, -1.0, 2.2, 5.8, 9.4, 13.0):
        p.append(part(s.circle(a, -65.8, 0.95, 12), 1.5, 12.5))
    p.append(part(s.box(-16, 17, -68, -63.5), 12.5, 15.5))
    # The central hall: a cross-shaped roof over the old court and the small copper dome before it.
    p.append(part(s.box(-19, 21, -33, -18.5), 15.0, 17.5, 2.5, 'hipped'))
    p.append(part(s.circle(0.5, -39, 6.0, 24), 15.0, 19.0, 3.0, 'dome'))
    # The late-1950s annexe: straight sides and the curved south facade round the court.
    cx, co, r = 0.0, 30.0, 31.5
    arc = []
    for i in range(25):
        t = math.radians(23 + (180 - 46) * i / 24)      # from the east side round through south to the west
        arc.append((cx + r * math.cos(t), co + r * math.sin(t)))
    p.append(part(s.ring([(-39, 3), (39, 3), (39, 40)] + arc + [(-39, 40)]), 0, 16.5))
    # Its two square end blocks, standing a little higher, and the attic band set back on the curve.
    p.append(part(s.box(30, 39, 24, 40), 16.5, 17.8))
    p.append(part(s.box(-39, -30, 24, 40), 16.5, 17.8))
    p.append(part(s.arc(cx, co, 25.0, 30.0, 20, 160), 16.5, 18.2))
    # The Grand Atrium: a glazed band and the low copper dome over the court.
    p.append(part(s.circle(cx, co, 24.5, 36), 16.5, 18.5))
    p.append(part(s.circle(cx, co, 24.0, 36), 18.5, 22.5, 4.0, 'dome'))
    # The glass canopy over the south entrance.
    p.append(part(s.box(-21, 20, 60, 70), 4.0, 4.6))
    # The ground, as OpenStreetMap outlines it, in metres east and north of the pin.
    ground = [(39.3, -40.1), (38.9, -3.3), (37.6, -3.3), (37.5, 1.8), (38.9, 1.8), (38.7, 38.5), (37.8, 38.6), (37.9, 43.5),
              (43.7, 43.3), (43.5, 61.6), (19.3, 61.9), (19.4, 63.9), (-19.1, 63.7), (-19.1, 61.3), (-43.6, 61.6),
              (-43.6, 43.4), (-37.8, 43.5), (-37.7, 38.7), (-38.7, 38.6), (-38.6, 1.8), (-37.5, 1.6), (-37.7, -3.1),
              (-38.7, -3.3), (-38.7, -39.6), (-29.5, -39.7), (-26.7, -45.6), (-21.9, -51.8), (-17.1, -55.7),
              (-12.2, -58.4), (-4.6, -61.7), (4.2, -61.8), (13.4, -58.8), (18.3, -55.8), (25.8, -49.0), (28.7, -44.4),
              (29.4, -39.7)]
    o = s.ring([(e, -n) for e, n in ground])
    # Its mark: the north front, the attic over the colonnade.
    mark = ['...#####...',
            '...#####...',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########']
    # Seen from the Court of Honour: the camera looks south at the portico.
    return {'o': [o], 'p': p, 'v': 180, 'g': mark}
