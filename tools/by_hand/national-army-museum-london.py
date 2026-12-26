"""National Army Museum, Royal Hospital Road, Chelsea, London (William Holford & Partners, begun 1961; rebuilt by BDP, reopened 2017).

Measured: plan and heights are read from the Environment Agency's 1 m lidar surface model. OpenStreetMap's outline has the
same shape but lies about 2.5 m too far to the north-west. Heights count from the pavement on Royal Hospital Road; the lane
on the south-west side is about 1.7 m lower. Shapes are from photographs of the front after 2017 (the architects' press
photograph on Archinect, one on Wikimedia Commons) and the Esri satellite view of the roofs. Estimated: the storey
heights of the front, how far its glass stands back, the posts, and the flare of the parapet. The back and sides were seen
only from above. Architects and dates: Wikipedia. `along` runs with the front to the north-east; `out` runs away from
Royal Hospital Road, to the south-east.
"""


def draw(h):
    s = h.site(43.95, 51.4861, -0.16)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def ell(d, base, top):
        """The front building's main outline, grown by d."""
        p.append(part(s.ring([(-22.8 - d, -53.6 - d), (12.8 + d, -53.6 - d), (12.8 + d, -20.0), (-22.8 - d, -20.0)]), base, top))
    # The front building: a glass ground floor set back behind posts, a brick storey over it, and a parapet that flares out.
    ell(-1.4, 0, 5.0)
    ell(0, 5.0, 10.8)
    ell(0.5, 10.8, 11.8)
    ell(1.0, 11.8, 13.0)
    for i in range(6):
        a = -22.8 + i * 6.96
        box(a, a + 0.8, -53.6, -52.8, 0, 5.0)
    for o in (-46.0, -38.0):
        box(-22.8, -22.0, o, o + 0.8, 0, 5.0)
    # The step back beside the entrance, on the left from the street, a little lower.
    box(11.4, 19.8, -44.8, -28.4, 0, 5.0)
    box(12.8, 21.0, -46.2, -28.4, 5.0, 9.4)
    box(12.8, 21.6, -46.8, -28.4, 9.4, 11.8)
    for a in (16.0, 20.2):
        box(a, a + 0.8, -46.2, -45.4, 0, 5.0)
    # The metal roof round a sunken plant deck, and the rooflight over the atrium.
    box(-22.6, 12.6, -53.2, -45.6, 13.0, 14.2)
    box(-22.6, -13.6, -45.6, -29.6, 13.0, 14.2)
    box(3.4, 12.6, -45.6, -29.6, 13.0, 14.2)
    box(-8.0, -2.0, -38.0, -31.0, 13.0, 13.7)
    box(-10.6, 1.6, -27.4, -20.6, 13.0, 13.8)
    # The two stair and lift towers between the front and the back.
    box(-23.4, -17.4, -29.6, -19.6, 0, 18.9)
    box(-17.4, -11.6, -29.6, -19.6, 0, 17.4)
    box(2.0, 13.6, -29.2, -19.4, 0, 19.0)
    box(13.6, 20.8, -28.4, -21.6, 0, 8.0)
    # The back building: a plain box with plant on its roof behind a low parapet.
    box(-22.4, 21.6, -20.0, 6.6, 0, 11.8)
    box(-22.4, 21.6, 5.4, 6.6, 11.8, 12.9)
    box(-22.4, -21.2, -19.0, 5.4, 11.8, 12.9)
    box(20.4, 21.6, -19.0, 5.4, 11.8, 12.6)
    box(-17.6, -13.4, -18.0, 4.0, 11.8, 13.6)
    box(12.6, 17.0, -10.0, 3.4, 11.8, 13.2)
    outline = [(-23.8, -54.6), (13.8, -54.6), (13.8, -46.8), (21.6, -46.8), (21.6, 6.6), (-22.4, 6.6), (-22.4, -19.6), (-23.8, -19.6)]
    # Its mark: the overhanging parapet, the brick storey, and the glass ground floor between its posts.
    mark = ['...########',
            '###########',
            '##########.',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '.#########.',
            '.#.#..#..#.',
            '.#.#..#..#.',
            '.#.#..#..#.']
    # Seen from Royal Hospital Road: the camera looks south-south-east.
    return {'o': [s.ring(outline)], 'p': p, 'v': 148, 'g': mark}
