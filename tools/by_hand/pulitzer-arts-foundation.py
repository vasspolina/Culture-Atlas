"""Pulitzer Arts Foundation, 3716 Washington Boulevard, Grand Center, St. Louis (Tadao Ando; opened October 2001;
lower level turned into galleries in 2014-15 with the exterior unchanged).

Two long, parallel bars of smooth concrete, equal in width, run back from Washington Boulevard with a shallow
reflecting pool between them. The east bar holds the double-height Main Gallery and is the taller; the west bar is
lower and has a planted roof. At the street end a block joins the two, and over it, on the east bar, a glazed upper
room sits under a thin roof slab that overhangs it on every side. The Contemporary Art Museum (Allied Works, 2003)
stands to the west across a courtyard and is drawn in its own file; the two do not touch.

Sources: OpenStreetMap way 379499176 (the outline, with the pool cut out of it; one height, 8 m) and way 1383661420
(the reflecting pool); Esri World Imagery at zoom 19 and 20 (the green roof of the west bar, the dark pool, the white
roof of the east bar and the raised slab at its north end; shadows show the east bar is the taller); photographs
seen, all on ArchEyes: from the north side of Washington Boulevard looking south-east (two views: the low west bar,
the taller east bar and the overhanging slab), from the west forecourt (the slab over the stair) and along the pool.
Published: 27,000 sq ft gross; the two bars equal in width; the Main Gallery about 7 m by 56 m and two storeys high
(Archiweb). The OpenStreetMap outline agrees with the imagery (both bars about 7.7 m wide, the pool 7 m); it is kept.
Estimated from the photographs: the east bar 9 m, the west bar 6 m, the glazed room 3 m on top of the east bar, the
slab's top 12.6 m, the stair head at the north-east corner 10.3 m.

Frame: h.site(119) at the corner of Washington and Spring, the frame of contemporary-art-museum-st-louis.py, so the
numbers read straight from OpenStreetMap: `along` runs east-south-east with Washington Boulevard, `out` runs
south-south-west into the block, in metres. The bars run along `out`.
"""
LAT, LON = 38.6407596, -90.2350379

WB = (58.9, 66.6)      # the west bar's sides (along)
EB = (73.6, 81.2)      # the east bar's sides
POOL_HEAD = 16.3       # where the joining block ends and the pool's head terrace begins (out)
SOUTH = 64.5
EAST_H, WEST_H = 9.0, 6.0

# OpenStreetMap way 379499176, as (along, out), with the pool notch.
OUTLINE = [(81.1, 64.6), (81.2, 2.4), (72.4, 2.3), (66.6, 2.3), (66.6, -1.8), (59.0, -1.8), (59.0, 4.1), (56.9, 4.1),
           (56.9, 13.3), (58.9, 13.3), (58.9, 30.0), (58.8, 64.4), (66.5, 64.6), (66.6, 20.9), (66.7, 16.3),
           (73.6, 16.3), (73.6, 20.9), (73.4, 64.6)]


def draw(h):
    s = h.site(119, LAT, LON)
    part = h.part
    p = []
    # The east bar, the Main Gallery, from the street to the south end.
    p.append(part(s.box(EB[0], EB[1], 2.4, SOUTH), 0, EAST_H))
    # The west bar, lower, with its head pushed out toward the street and a small step on its west side.
    p.append(part(s.box(WB[0], WB[1], 4.1, SOUTH), 0, WEST_H))
    p.append(part(s.ring([(59.0, -1.8), (66.6, -1.8), (66.6, 4.1), (59.0, 4.1)]), 0, WEST_H))
    p.append(part(s.box(56.9, WB[0], 4.1, 13.3), 0, WEST_H))
    # The block joining the two bars at the street end, as high as the east bar.
    p.append(part(s.box(WB[1], EB[0], 2.3, POOL_HEAD), 0, EAST_H))
    # The stair head at the north-east corner.
    p.append(part(s.box(75.5, EB[1], 2.4, 9.0), EAST_H, 10.3))
    # The glazed upper room over the joining block and the east bar's north end, and the slab overhanging it.
    p.append(part(s.box(67.5, 80.0, 3.5, 14.5), EAST_H, 12.0))
    p.append(part(s.box(63.0, 82.0, 0.5, 17.5), 12.0, 12.6))

    o = [s.ring(OUTLINE)]
    # Its mark: seen from Washington Boulevard, the thin slab over the glass room, the tall east bar on the left and
    # the lower west bar on the right.
    mark = ['..#########',
            '...#.....#.',
            '########...',
            '########...',
            '###########',
            '###########']
    # From Washington Boulevard west of the building, looking south-east at the street end and the west bar.
    return {'o': o, 'p': p, 'v': 150, 'g': mark}
