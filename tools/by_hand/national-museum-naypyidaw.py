"""National Museum of Myanmar, Naypyidaw (opened 2015; by the Yazahtani road, beside the National Library and Archives).

A grey two-storey entrance block with a taller open portico on four piers faces east to the forecourt. Behind it stand
four square gallery blocks joined by short links, each roofed in red hipped squares, the north-east one with a raised
square at its middle.

Sources: OpenStreetMap (way 286238960's neighbour 286238961, named National Museum: one coarse outline round all the
blocks); Esri's aerial (zoom 17) for the blocks, the roof squares and the links, which the outline fits within 3 m
except at the entrance block, drawn here from the aerial. Photographs of the front with the museum's name on the
portico (blog.bangkokair.com, myanmaritv.com, the museum's Facebook page) and one from the road (researchgate.net).
Heights: none published. Read from the photographs: the entrance block has two storeys of tall glazing (10.5 m), the
portico stands a storey higher (14 m; about eight times the people beside it); the galleries' walls are level with the
entrance block and their roofs (about 5 m) are estimated from the aerial's roof squares at the usual pitch.

`along` runs east (bearing 88.5) from the record's pin; `out` runs south.
"""


def draw(h):
    s = h.site(88.5)
    p = []

    def B(a0, a1, o0, o1, b, t, r=0, sh=''):
        p.append(h.part(s.box(a0, a1, o0, o1), b, t, r, sh))

    def grid(A, O, wall=10, roof=5):
        for i in range(len(A) - 1):
            for j in range(len(O) - 1):
                B(A[i], A[i + 1], O[j], O[j + 1], 0, wall + roof, roof, 'hipped')

    grid((-90, -53, -16, 20), (-38, 0, 38))            # middle block, six squares
    grid((-42, -5, 32), (-127, -88, -49))              # north-east block
    B(-20, 10, -105, -72, 0, 19, 5, 'hipped')          # its raised middle
    grid((-130, -92, -55), (-125, -87, -49))           # north-west block
    grid((-52, -15, 22), (52, 91, 130))                # south block
    B(57, 92, -35, 37, 0, 10.5)                        # entrance block, parapet hiding the roof
    B(60, 89, -32, 34, 10.5, 13.5, 3, 'hipped')
    B(92, 106, -9, 13, 0, 14)                          # portico
    for a0, a1, o0, o1 in ((20, 57, -5, 8), (-55, -42, -92, -85), (-8, -2, -49, -38), (-78, -72, -49, -38),
                           (-22, -16, 38, 52)):
        B(a0, a1, o0, o1, 0, 5)
    o = [(-130, -125), (-55, -125), (-55, -127), (32, -127), (32, -49), (-2, -49), (-2, -38), (20, -38), (20, -5),
         (57, -5), (57, -35), (92, -35), (92, -9), (106, -9), (106, 13), (92, 13), (92, 37), (57, 37), (57, 8),
         (20, 8), (20, 38), (-16, 38), (-16, 52), (22, 52), (22, 130), (-52, 130), (-52, 52), (-22, 52), (-22, 38),
         (-90, 38), (-90, -38), (-78, -38), (-78, -49), (-130, -49)]
    return {'o': [s.ring(o)], 'p': p, 'v': 268.5, 'g': [
        '...........',
        '...#####...',
        '...#####...',
        '####...####',
        '####.#.####',
        '####.#.####',
        '####.#.####']}
