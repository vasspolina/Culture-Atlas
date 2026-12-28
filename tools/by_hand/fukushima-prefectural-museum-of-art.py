"""Fukushima Prefectural Museum of Art (Masato Otaka's office, 1984): red metal roofs round a court, with a glass-topped entrance hall.

Architect and year come from the Agency for Cultural Affairs (bunka.go.jp/kindai), which also gives the entrance hall an 18 m ceiling. Every
roof plane is measured: Fukushima's PLATEAU city model (2025) has them all, and its lowest ground, 75.8 m, was corrected to the lawn in front,
78.1 m by the mapping agency's lidar, so the hall's lantern stands 18.1 m high, as the ceiling figure asks. From photographs (f-kankou.jp,
tabiiro.jp, bunka.go.jp): the overhanging nose of the entrance and the box lanterns on the corner pavilions (one height is measured, the other two
taken from it). Estimated: how far the nose is cut away. Left out: the prefectural library next door, which shares
the outline on OpenStreetMap and in the city model and has grey roofs; the rear lift houses; the pond.
`along` runs south-east (122.9 degrees), `out` runs south-west, from the hill to the lawn.
"""

G = 2.3     # the lawn above the model's lowest ground


def draw(h):
    s = h.site(122.9, 37.76818, 140.45696)
    p = []
    def flat(pts, top, base=0):
        p.append(h.part(s.ring(pts), base, round(top - G, 1)))
    def tilt(pts, low, high, down, base=0):
        """One roof plane; down: the way it falls, in degrees from along towards out."""
        q = h.part(s.ring(pts), base, round(high - G, 1), round(high - low, 1), 'skillion')
        q[5] = round((122.9 + down) % 360, 1)
        p.append(q)
    # The entrance hall: two long slopes, the glazed lantern between them, the slope that returns along the front.
    tilt([(-7.5, -12.8), (-22.1, -12.8), (-22.1, 17.9), (-7.5, 32.8)], 7.2, 17.2, 0)
    tilt([(-37.2, -5.8), (-37.2, 12.2), (-28.3, 21.2), (-25, 17.9), (-25, -12.8), (-34.9, -12.8), (-34.9, -5.8)], 8.9, 17.2, 180)
    flat([(-25, -12.8), (-22.1, -12.8), (-22.1, 17.9), (-25, 17.9)], 20.4)
    tilt([(-34.3, 19.9), (-53.7, 19.9), (-53.7, 21), (-58.3, 21), (-53, 26.4), (-20.9, 26.6), (-19.5, 28), (-13.4, 28), (-13.4, 32.8), (-7.5, 32.8), (-22.1, 17.9), (-25, 17.9), (-28.3, 21.2), (-34.3, 21.2)], 7.2, 17.2, 90)
    tilt([(-34.3, 21.2), (-28.3, 21.2), (-37.2, 12.2), (-41.3, 15.8), (-68.6, 15.8), (-61.9, 22.4), (-59.8, 22.4), (-58.3, 21), (-53.7, 21), (-53.7, 19.9), (-34.3, 19.9)], 8.9, 15.9, 270)
    # The nose over the door.
    tilt([(-19.5, 26.6), (-16.4, 25), (-16.4, 40), (-19.5, 40)], 10.4, 12.5, 180)
    tilt([(-16.4, 25), (-13.4, 26.6), (-13.4, 40), (-16.4, 40)], 10.4, 12.5, 0)
    tilt([(-19.5, 40), (-16.4, 40), (-16.4, 46.4), (-19.5, 46.4)], 10.4, 12.5, 180, 4.2)
    tilt([(-16.4, 40), (-13.4, 40), (-13.4, 46.4), (-16.4, 46.4)], 10.4, 12.5, 0, 4.2)
    # The corner pavilions, each under a hipped roof with a box on top.
    def pavilion(a0, a1, o0, o1, b0, b1, c0, c1, sides='nsew'):
        if 'n' in sides: tilt([(a0, o0), (a1, o0), (b1, c0), (b0, c0)], 11.4, 15.9, 270)
        if 's' in sides: tilt([(a0, o1), (a1, o1), (b1, c1), (b0, c1)], 11.4, 15.9, 90)
        if 'w' in sides: tilt([(a0, o0), (b0, c0), (b0, c1), (a0, o1)], 11.4, 15.9, 180)
        if 'e' in sides: tilt([(a1, o0), (b1, c0), (b1, c1), (a1, o1)], 11.4, 15.9, 0)
        flat([(b0, c0), (b1, c0), (b1, c1), (b0, c1)], 18.3)
    pavilion(-87.7, -72.1, -13.4, 2.3, -81.2, -78.7, -6.7, -4.4)
    pavilion(-87.7, -72.1, 6, 31.1, -81.1, -78.8, 12.4, 24.2)
    pavilion(-68.6, -53, 15.8, 31.3, -61.9, -59.8, 22.4, 24.6, 'sw')
    tilt([(-53, 31.3), (-53, 26.4), (-58.3, 21), (-59.8, 22.4), (-59.8, 24.6)], 11.4, 15.9, 0)
    flat([(-81.8, 2.3), (-72.1, 2.3), (-72.1, 6), (-81.8, 6)], 10)
    flat([(-72.1, 6), (-63.7, 6), (-63.7, 15.8), (-68.6, 15.8), (-68.6, 22.3), (-72.1, 22.3)], 10.1)
    flat([(-73.2, -15.4), (-68.6, -15.4), (-68.6, -8.4), (-72.1, -8.4), (-72.1, -13.4), (-73.2, -13.4)], 10.2)
    # The court, a terrace over the ground floor.
    flat([(-72.1, -8.4), (-68.5, -8.4), (-68.5, -7), (-41, -7), (-41, -13.6), (-34.9, -13.6), (-34.9, -5.8), (-37.2, -5.8), (-37.2, 12.2), (-41.3, 15.8), (-63.7, 15.8), (-63.7, 6), (-68.6, 6), (-68.6, 2.3), (-72.1, 2.3)], 6.6)
    # The long range at the back, one ridge from end to end; its near slope comes down in two broad aprons.
    tilt([(-68.6, -32.6), (-29, -32.3), (-7, -32.3), (42.2, -31.9), (42.2, -28.9), (61.4, -28.8), (61.4, -21.6), (-68.6, -22.7)], 11.2, 16.6, 270)
    flat([(-29, -35.6), (-12.2, -35.6), (-12.2, -32.3), (-29, -32.3)], 10.6)
    tilt([(-68.6, -22.7), (-68.6, -7), (-41, -7), (-41, -20), (21.9, -19.4), (21.9, -3), (37.4, -3), (37.4, -19.3), (61.4, -19.1), (61.4, -21.6)], 7.2, 16.6, 90)
    flat([(-41, -20), (-28.2, -19.8), (-28.2, -12.8), (-34.9, -12.8), (-34.9, -13.6), (-41, -13.6)], 10.2)
    flat([(-28.2, -19.8), (21.9, -19.4), (21.9, -13.1), (-28.2, -12.8)], 6.5)
    flat([(37.4, -19.3), (61.4, -19.1), (61.4, -13), (37.4, -13)], 6.5)
    tilt([(12.2, -13.9), (20.4, -13.9), (20.4, -3), (12.2, -3)], 7.1, 12.4, 90)
    flat([(12.2, -3), (39.4, -3), (39.4, 1.5), (37.6, 1.5), (37.6, 11.7), (21.4, 11.7), (21.4, 1.5), (12.2, 1.5)], 6.5)
    flat([(20.4, -13.1), (21.9, -13.1), (21.9, -3), (20.4, -3)], 6.5)
    flat([(37.4, -13), (39.4, -13), (39.4, -3), (37.4, -3)], 6.5)
    flat([(-48.9, -39.2), (-33.9, -39.2), (-33.9, -32.4), (-48.9, -32.4)], 6.6)
    o = [(-87.7, -13.4), (-73.2, -13.4), (-73.2, -15.4), (-68.6, -15.4), (-68.6, -32.6), (-48.9, -32.6), (-48.9, -39.2), (-33.9, -39.2), (-33.9, -32.4), (-29, -32.4), (-29, -35.6), (-12.2, -35.6), (-12.2, -32.3),
         (42.2, -31.9), (42.2, -28.9), (61.4, -28.8), (61.4, -13), (39.4, -13), (39.4, 1.5), (37.6, 1.5), (37.6, 11.7), (21.4, 11.7), (21.4, 1.5), (12.2, 1.5), (12.2, -13), (-7.5, -12.8), (-7.5, 32.8), (-13.4, 32.8),
         (-13.4, 46.4), (-19.5, 46.4), (-19.5, 26.6), (-53, 26.4), (-53, 31.3), (-68.6, 31.3), (-68.6, 22.3), (-72.1, 22.3), (-72.1, 31.1), (-87.7, 31.1), (-87.7, 6), (-81.8, 6), (-81.8, 2.3), (-87.7, 2.3)]
    mark = ['.....###...',
            '.....#.#...',
            '..#..###...',
            '.###.####..',
            '#####.####.',
            '#.#.#.#####',
            '###.#######',
            '##..##.#.#.',
            '##..##.#.#.']
    return {'o': [s.ring(o)], 'p': p, 'v': 0, 'g': mark}
