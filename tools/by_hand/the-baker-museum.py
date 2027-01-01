"""The Baker Museum, Artis-Naples, 5833 Pelican Bay Boulevard, Naples, Florida.

A long three-storey block on the west side of the Artis-Naples plaza, opposite the concert hall. Its north half is the
museum of 1999 (Eugene Aubry), a plain box with a pyramid skylight; in 2019 Weiss/Manfredi rebuilt it after Hurricane Irma
and lengthened it to the south, with one curving wall of pale stone along the plaza and, at the south end, an open terrace
held in a stone frame two storeys high. The concert hall with the green roofs (Hayes Hall), where the record's pin lies,
is another building and is not drawn.
Sources: OpenStreetMap way 523329027 (the whole block with its curved east wall), which the Esri aerial confirms. The
2018 laser survey of south-west Florida (USGS 3DEP): the north half, 16.4 m above the plaza, and the skylight, 20; the
south half was then being built. Photographs with the museum's lettering on the curved wall and of the framed south end
(Wikimedia Commons: Artis-Naples, The Baker Museum; Weiss/Manfredi's own pages; Designboom).
Measured: roof 16.4 (north half), skylight 20.
Read from the photographs: the south half keeps the same roof line; the frame's opening from about 5 m to about 15.4 m.
Left out: the outside stair and the scoop under the curved wall, the dark metal base, roof machinery, the gate sculpture.

`along` runs east-north-east across the block (bearing 70.05); `out` runs down its length to the south-south-east.
"""


def draw(h):
    s = h.site(70.05, 26.2161, -81.804)
    p = []
    east = [(-38.1, -17), (-38, -12.3), (-37.9, -9.2), (-36.4, 1.3), (-35.7, 5.9), (-34, 17.4), (-33.9, 21.8), (-34.2, 25.3), (-35.3, 28.6),
            (-36.7, 31), (-38.6, 34.3), (-39.7, 36.6), (-40.5, 39.7), (-40.6, 43.6), (-39, 57)]
    p.append(h.part(s.ring([(-57.2, -17)] + east + [(-57.2, 57)]), 0, 16.4))
    p.append(h.part(s.box(-53, -44, 1, 10), 16.4, 20, 3.6, 'pyramidal'))
    # the framed terrace at the south end
    a0, a1, o0, o1 = -57.2, -38.4, 57, 66.5
    p.append(h.part(s.box(a0, a1, o0, o1), 0, 6.2))
    p.append(h.part(s.box(a0, a1, o0, o1), 15.4, 16.4))
    p.append(h.part(s.box(a0, a0 + 3, o0, o1), 6.2, 15.4))
    p.append(h.part(s.box(a1 - 3, a1, o0, o1), 6.2, 15.4))
    p.append(h.part(s.box(a0 + 3, a1 - 3, o0, o0 + 4), 6.2, 15.4))
    o = [(-57.2, -17)] + east + [(-38.4, 57), (-38.4, 66.5), (-57.2, 66.5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 300, 'g': [
        '###########',
        '###########',
        '####...####',
        '####...####',
        '####...####',
        '###########',
        '..#######..']}
