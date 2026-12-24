"""Mansudae Art Studio, Phyongchon District, Pyongyang (founded 1959; a walled campus of over 120,000 square metres;
architects not published).

Drawn: the forecourt inside the east gate and the blocks that stand round it, not the whole campus. On the north side
of the forecourt the bronze of Kim Il Sung and Kim Jong Il on horseback (unveiled February 2012) rides a white stone
plinth in front of a hedge of firs, with a low flat-fronted block behind it and a tall white block with piers to the
north-east. West of the forecourt two studio blocks end in blank walls that carry mosaic portraits: the Kim Jong Il
mosaic on the end of a five-storey range north of the avenue, the Kim Il Sung mosaic on a block south of it, with a
five-storey office range running south from that. The south side is closed by a large hall with a hipped blue roof
between two blue-roofed wings; the gate is flanked by a block on its north and a long slab on its south.

Sources. OpenStreetMap: the campus is relation 6102077, named for the studio, with the two statues as nodes; every
footprint here is one of its building ways, squared to the campus grid (which lies 4.8 degrees off the compass).
Esri World Imagery for the roofs and the lean of the walls. Wikimedia Commons photographs: the statue from the south
with the fir hedge, the low block and the north-east tower behind ("STATUES OF THE GREAT LEADERS ON HORSEBACK ...
OCT 2012", "At the Mansudae Art Studio", "Laika ac Mansudae Art Studio"); the Kim Jong Il mosaic block and its range
("PYONGYANG CITY DPRK ... OCT 2012", "Propaganda at Mansudae Art Studio"); the Kim Il Sung mosaic block and the
office range ("PYONGYANG DPR KOREA OCT 2012", "North Korea 041"). The blue-roofed hall is newer than those
photographs and is drawn from the aerial view alone. Nothing but the campus area is published: every height is an
estimate, from storeys counted in the photographs (about 3.6 m each) or, for the blue-roofed hall, the north-east
tower's back and the gate blocks, from the lean and shadows in the aerial view.

The record's pin (39.0436, 125.7272) lies about 3.5 km north-north-east of the campus, so the frame is set at the
statue, 39.013578, 125.716230. `along` runs west to east with the campus avenue, towards the gate; `out` runs south,
away from the statue's back; the statue faces out.
"""


def draw(h):
    s = h.site(94.8, 39.013578, 125.716230)
    part = h.part
    p, o = [], []

    def block(a0, a1, o0, o1, top, roof=0, shape='', base=0, ground=True):
        r = s.box(a0, a1, o0, o1)
        p.append(part(r, base, top, roof, shape))
        if ground:
            o.append(r)

    # The statue: the stone plinth and the two riders on it.
    block(-7.0, 7.0, -2.5, 2.5, 3.0)
    block(-5.5, -1.0, -1.0, 1.0, 8.0, base=3.0, ground=False)
    block(0.5, 5.0, -1.0, 1.0, 8.5, base=3.0, ground=False)

    # Behind the statue: the low block whose flat front shows over the firs.
    block(-16.7, 26.7, -38.0, -24.4, 9.0)
    # North-east: a hall, a link, and the tall white block with piers (an H in plan).
    block(-10.3, 12.5, -85.8, -54.6, 14.0)
    block(13.6, 34.6, -83.5, -58.7, 14.0)
    block(36.8, 61.6, -66.0, -57.2, 32.0)
    block(36.6, 61.0, -88.0, -78.7, 32.0)
    block(43.0, 55.4, -78.7, -66.0, 32.0)

    # West, north of the avenue: the five-storey range, the end block with the Kim Jong Il mosaic on its wall
    # to the forecourt, and the taller studio block behind them.
    block(-116.3, -56.5, 0.4, 22.7, 18.0)
    block(-56.5, -40.5, -5.5, 22.5, 22.0)
    block(-44.0, -40.5, -1.0, 18.0, 24.0, base=22.0, ground=False)
    block(-86.1, -40.6, -31.2, -5.5, 28.0)

    # West, south of the avenue: the block with the Kim Il Sung mosaic, the office range running south from it,
    # and the studio ranges behind with their tower.
    block(-67.5, -37.3, 51.4, 64.9, 22.0)
    block(-69.2, -54.4, 64.9, 113.2, 19.0)
    block(-154.3, -69.2, 76.6, 91.9, 16.0)
    block(-154.4, -138.8, 91.9, 119.0, 16.0)
    block(-134.5, -118.9, 54.5, 76.6, 30.0)

    # South: the hall with the hipped blue roof between its two wings, a lower front to the forecourt between
    # the wings and a lower range along the back.
    block(-32.2, -15.0, 79.5, 134.3, 23.0)
    block(24.5, 41.6, 79.5, 134.3, 23.0)
    block(-15.0, 24.5, 79.5, 90.0, 18.0)
    block(-15.0, 24.5, 90.0, 134.3, 22.0)
    block(-13.0, 22.5, 91.0, 133.0, 28.0, 6.0, 'hipped', base=22.0, ground=False)
    block(-24.7, 34.5, 134.3, 142.2, 16.0)

    # The gate side: the block north of the gate with its lower wing, and the long slab south of it.
    block(37.2, 81.0, -1.0, 16.0, 16.0)
    block(48.7, 71.5, -35.2, -1.0, 10.0)
    slab = s.ring([(70.4, 50.8), (59.5, 152.7), (73.6, 154.1), (84.5, 52.2)])
    p.append(part(slab, 0, 22.0))
    o.append(slab)

    # Its mark: the two riders on their plinth.
    mark = ['..#.....#..',
            '.##....##..',
            '####..####.',
            '.####..####',
            '.####..####',
            '.#..#..#..#',
            '.#..#..#..#',
            '.##########',
            '###########',
            '###########']
    # Seen as a visitor comes in: the camera looks in through the east gate, west-north-west, the statue ahead.
    return {'o': o, 'p': p, 'v': 300, 'g': mark}
