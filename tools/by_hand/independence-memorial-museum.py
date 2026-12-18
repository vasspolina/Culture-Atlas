"""Independence Memorial Museum, Windhoek (Mansudae Overseas Projects, Pyongyang; ground broken 2011, opened March 2014).

A three-legged gold frame, triangular in plan with sides of about 40 m (published: "40 metres by 40 metres", at least
40 m high, five floors), holds a raised drum, the cylindrical exhibition block, with the national sun on it. The drum
hangs from about 12.5 m to 31 m and bulges out through the open middle of each side of the frame; beneath it the ground
is open but for a central column with a flared head. Each corner of the frame is a gold pier with a dark glass prism on
its tip, where the glass lifts run. Above the drum a band of dark glass (the restaurant floor), then the frame's top
band, cut by one more dark slit, to 40 m.

OpenStreetMap (way 311181729 and its parts, assets/buildings/independence-memorial-museum.json) maps it closely: the
triangle, the six corner prisms, the drum ring and the top band are kept from there (copied below). What it has wrong is a solid
block 8 m high over the whole footprint, which the photographs show is open ground; that is dropped, and the drum's
underside and the central column are drawn instead. Sources: the aerial view from the north-west (Wikimedia Commons,
"Unabhängigkeits-Gedenkmuseum Windhoek, Luftaufnahme (2017)"), the three views past the Christuskirche from the north
west ("Windhuk Christuskirche & Independence Memorial Museum 1-3"), Esri satellite imagery (the triangular roof, apex
to the south-east) and the descriptions on Wikipedia and dark-tourism.com. Published: the 40 m height and the 40 m
sides. Estimated from the photographs, scaled on the 40 m pier: drum 12.5 to 31.2 m with a recessed band at 16.6 to
18.4 m, the slits at 31.2 to 32.3 m and 34.5 to 35.6 m, the column 0 to 12.5 m. The roof is drawn flat at 40 m; the
satellite view shows a white roof with terraces in the three corners, of unknown height.

`along` runs north-north-east along the main (north-west) front, from the west corner (along -22) to the north
corner (along 16.7); `out` runs south-east, into the building: the front stands at out = -9.5, the rear apex at
out = 25.7. The pin is on the building, about 3 m from the drum's centre.
"""

# The mapped rings kept, [lon, lat], copied from OpenStreetMap as it stood before this file (unclosed; closed below).
LEGS = [
    [[17.088121, -22.568871], [17.088159, -22.568825], [17.088143, -22.568794], [17.088083, -22.568867]],
    [[17.087852, -22.568839], [17.087886, -22.568843], [17.08785, -22.568766], [17.087829, -22.568792]],
    [[17.088042, -22.568594], [17.088057, -22.568623], [17.087969, -22.568615], [17.087989, -22.56859]],
    [[17.087829, -22.568792], [17.087797, -22.568832], [17.087852, -22.568839]],
    [[17.088042, -22.568594], [17.087989, -22.56859], [17.08802, -22.568551]],
    [[17.088159, -22.568825], [17.088121, -22.568871], [17.088186, -22.568879]],
]
DRUM = [[17.087849, -22.568743], [17.087858, -22.568704], [17.087877, -22.56867], [17.087907, -22.568642],
        [17.087944, -22.568622], [17.087969, -22.568615], [17.088057, -22.568623], [17.088099, -22.568648],
        [17.088123, -22.568674], [17.08814, -22.568705], [17.088149, -22.568748], [17.088143, -22.568794],
        [17.088083, -22.568867], [17.088047, -22.568883], [17.087999, -22.568891], [17.087951, -22.568883],
        [17.087916, -22.568867], [17.087886, -22.568843], [17.08785, -22.568766]]
TOP = [[17.08785, -22.568766], [17.087886, -22.568843], [17.088083, -22.568867], [17.088143, -22.568794],
       [17.088057, -22.568623], [17.087969, -22.568615]]
OUTLINE = [[17.087886, -22.568843], [17.087916, -22.568867], [17.087951, -22.568883], [17.087999, -22.568891],
           [17.088047, -22.568883], [17.088083, -22.568867], [17.088186, -22.568879], [17.088143, -22.568794],
           [17.088149, -22.568748], [17.08814, -22.568705], [17.088123, -22.568674], [17.088099, -22.568648],
           [17.088057, -22.568623], [17.08802, -22.568551], [17.087969, -22.568615], [17.087944, -22.568622],
           [17.087907, -22.568642], [17.087877, -22.56867], [17.087858, -22.568704], [17.087849, -22.568743],
           [17.08785, -22.568766], [17.087797, -22.568832]]


def closed(r):
    return [list(q) for q in r] + [list(r[0])]


def draw(h):
    s = h.site(36.6)
    part = h.part
    p = []
    # The three corner legs, gold piers with dark glass prisms on their tips, all to 40 m (mapped).
    for leg in LEGS:
        p.append(part(closed(leg), 0, 40.0))

    def shrink(ring, f):
        pts = ring[:-1]
        cx, cy = sum(q[0] for q in pts) / len(pts), sum(q[1] for q in pts) / len(pts)
        r = [[round(cx + (q[0] - cx) * f, 6), round(cy + (q[1] - cy) * f, 6)] for q in pts]
        return r + [r[0]]
    drum = closed(DRUM)   # the drum, bulging through the three sides of the frame (mapped)
    top = closed(TOP)   # the frame's top band, a truncated triangle between the legs (mapped)
    # The central column with its flared head, under the drum.
    ca, co = -2.5, 2.0
    p.append(part(s.circle(ca, co, 2.8, 16), 0, 9.5))
    p.append(part(s.circle(ca, co, 4.2, 16), 9.5, 10.6))
    p.append(part(s.circle(ca, co, 5.8, 16), 10.6, 11.6))
    # The drum's underside, drawn in a step, then the drum with its recessed band.
    p.append(part(s.circle(-2.5, 1.5, 12.8, 36), 11.6, 12.5))
    p.append(part(drum, 12.5, 16.6))
    p.append(part(shrink(drum, 0.96), 16.6, 18.4))
    p.append(part(drum, 18.4, 31.2))
    # The dark glass band over the drum (the restaurant), set back, then the top band with its slit.
    p.append(part(shrink(drum, 0.9), 31.2, 32.3))
    p.append(part(top, 32.3, 34.5))
    p.append(part(shrink(top, 0.95), 34.5, 35.6))
    p.append(part(top, 35.6, 40.0))
    # Its mark: the front, the gold frame with the drum and the sun hanging in it, the column beneath.
    mark = ['###########',
            '###########',
            '#.........#',
            '#.#######.#',
            '#.#######.#',
            '#.###.###.#',
            '#.#######.#',
            '#.#######.#',
            '#..#####..#',
            '#....#....#',
            '#....#....#']
    # Seen from the plaza and the Sam Nujoma statue, looking south-east at the north-west front.
    return {'o': [closed(OUTLINE)], 'p': p, 'v': 127, 'g': mark}
