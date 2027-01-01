"""Traditional Arts and Ethnology Centre (TAEC), Ban Khamyong, Luang Prabang (a French colonial judge's house of the
1920s on the slope of Phou Si, a museum since 2007).

A long single-storey house on a high base under one tiled gable roof. At its south-west end a gabled porch on two
square pillars, under a Lao two-tier roof, stands at the head of a broad flight of seven steps.

Sources: OpenStreetMap (way 374819318, named, 8.7 by 21.3 m, kept; Esri's aerial shows the roof under trees in the same
place); photographs of the entrance with the centre's name board over the door (alamy.com, exofoundation.org,
asiakingtravel.com, sonnige-pfade.de 2022): the porch square on and from the left, with the main gable behind it.
The entrance is placed at the south-west end: the footpath OpenStreetMap maps turns round that end, the other end
stands against a neighbour, and the front is in full sun in every photograph.
Heights are read from the photographs against a man on the top step, none is published: base 1.4, porch pillars to
4.4, porch gable 6.8, eaves 5, main ridge 8.

`along` runs north-north-east (bearing 32.1) along the house from the record's pin, which is at its middle; `out` runs
east-south-east.
"""


def draw(h):
    s = h.site(32.1, 19.8886237, 102.1353102)

    def B(a0, a1, o0, o1, b, t, r=0, shape='', across=0):
        q = h.part(s.box(a0, a1, o0, o1), b, t, r, shape)
        q[6] = across
        return q

    p = [B(-10.65, 10.65, -4.33, 4.33, 0, 8, 3, 'gabled'),
         # the porch: base, two pillars, its roof
         B(-13.9, -10.65, -2.6, 2.6, 0, 1.4),
         B(-13.8, -13.4, -2.5, -2.1, 1.4, 4.4), B(-13.8, -13.4, 2.1, 2.5, 1.4, 4.4),
         B(-14.3, -10.65, -3.0, 3.0, 4.4, 6.8, 2.4, 'gabled', 1),
         # the steps
         B(-15.1, -13.9, -3.0, 3.0, 0, 1.0), B(-16.3, -15.1, -3.4, 3.4, 0, 0.6), B(-17.5, -16.3, -3.8, 3.8, 0, 0.25)]
    o = [(10.65, -4.33), (10.65, 4.33), (-10.65, 4.33), (-10.65, 3.8), (-17.5, 3.8), (-17.5, -3.8), (-10.65, -3.8),
         (-10.65, -4.33)]
    return {'o': [s.ring(o)], 'p': p, 'v': 32, 'g': [
        '.....#.....',
        '....###....',
        '...#####...',
        '..#######..',
        '.#########.',
        '..#.....#..',
        '..#.....#..',
        '.#########.',
        '###########']}
