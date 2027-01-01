"""T. Stell Newman Visitor Center, War in the Pacific National Historical Park, Marine Corps Drive, Santa Rita-Sumai,
Guam (a former Navy building outside the gate of Naval Base Guam, the park's visitor centre since 2007).

A tan concrete block under a deep green fascia that stands forward of the walls; on the front, towards the road, two
tall fins rise past the roof on either side of the dark glazed middle. A low entrance link with the centre's name
joins it on the left to a long low wing, in front of which the Japanese midget submarine lies.

Sources: OpenStreetMap (way 51526541, named; Esri's aerial agrees within 1 m); photographs captioned with the centre's
name: the National Park Service's own (nps.gov/wapa), Pacific Historic Parks, alamy.com, on-walkabout.net (2015): the
front square on and from both sides, the north-east side with its steps, the low wing behind the submarine.
Heights are read from the photographs, none is published: the link 3.8 (a door and the sign band), the block 8 (a
little over twice the link), the fins 9.8, the low wing 3.2.

`along` runs north-east (bearing 37.6) along the front from the block's south corner, 9 m east of the record's pin;
`out` runs south-east, towards the road.
"""


def draw(h):
    s = h.site(37.6, 13.4224049, 144.6756399)
    B = lambda a0, a1, o0, o1, b, t: h.part(s.box(a0, a1, o0, o1), b, t)
    p = [B(0, 17.7, -30.3, 0, 0, 8),
         B(-0.8, 18.5, -31.1, 0.8, 6.4, 8),          # the fascia
         B(4.2, 6.6, 0, 2.2, 0, 9.8),                # the two fins
         B(11.1, 13.5, 0, 2.2, 0, 9.8),
         B(-9.6, 0, -11.5, -2.2, 0, 3.8),            # the entrance link
         B(-45, -9.6, -7.9, -2.2, 0, 3.2)]           # the low wing
    o = [(0, 0), (17.7, 0), (17.7, -30.3), (0, -30.3), (0, -11.5), (-9.6, -11.5), (-9.6, -7.9), (-45, -7.9), (-45, -2.2),
         (0, -2.2)]
    return {'o': [s.ring(o)], 'p': p, 'v': 308, 'g': [
        '....#...#..',
        '...########',
        '...########',
        '...##.#.###',
        '#####.#.###',
        '#####.#.###']}
