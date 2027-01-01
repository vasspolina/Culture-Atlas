"""African American Museum, 3536 Grand Avenue, Fair Park, Dallas, Texas.

Built for the museum in 1993 (Arthur Rice): a cross of four two-storey arms in ivory stone, each under a metal barrel vault,
meeting at a round drum with a shallow metal dome. A flat-roofed block fills the north-east corner of the cross, and the
entrance stands in the south-east corner, on the diagonal, facing a round forecourt.

Sources: OpenStreetMap way 27113100 (named for the museum) for the wall lines, checked on the Esri aerial, which also
gives the dome's centre and width; photographs of the entrance corner and of the arm ends (gsr-andrade.com, who restored
it; dallasnews.com; fairparkdallas.com), each with the museum's name on the wall, and two drone views.
Heights are read from the photographs by the two storeys of the arms and by people at the door, none is published:
eaves 9.5, vault crowns 13, drum 14.5, dome top 20.5, corner block 9.5, entrance canopy 4.
Left out: the shaped end walls and their projecting bays, the garden walls, roof machinery.

`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 32.7792, -96.7643)
    p = []

    def box(a0, a1, o0, o1, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top, roof, shape))

    c = (-13.4, 15.4)
    # the four arms under barrel vaults
    box(-41, -19, 9.9, 20.9, 13, 3.5, 'round')
    box(-8, 14.8, 9.9, 20.9, 13, 3.5, 'round')
    box(-18.9, -7.9, 20.9, 43.4, 13, 3.5, 'round')
    box(-19, -8, -12.2, 9.9, 13, 3.5, 'round')
    # flat block in the north-east corner
    box(-8, 14.8, -12.1, 9.9, 9.5)
    # drum and dome over the crossing
    p.append(h.part(s.circle(c[0], c[1], 8, 32), 0, 14.5))
    p.append(h.part(s.circle(c[0], c[1], 9.3, 32), 14.5, 20.5, 6, 'dome'))
    # entrance canopy across the south-east corner
    p.append(h.part(s.ring([(-7.9, 20.9), (-3.4, 20.9), (-7.9, 25.2)]), 0, 4))
    o = [(-41, 9.9), (-19, 9.9), (-19, -12.2), (14.8, -12.1), (14.8, 20.9), (-3.4, 20.9), (-7.9, 25.2), (-7.9, 43.4), (-18.9, 43.4),
         (-18.9, 20.9), (-41, 20.9)]
    return {'o': [s.ring(o)], 'p': p, 'v': 315, 'g': [
        '....###....',
        '...#####...',
        '...#####...',
        '.###.#.###.',
        '####.#.####',
        '###########',
        '#####.#####']}
