"""Musée Würth France Erstein, rue Georges Besse, Erstein (Alsace), beside the offices of Würth France.

Two long bare concrete blocks side by side, each with a taller glass lantern over its middle, joined by a lower part that ends
in an open porch between them on the forecourt.

Sources: IGN LiDAR HD (surface less terrain) for heights; OpenStreetMap way 77512589, named for the museum, for the walls (the scan
agrees to half a metre); the IGN aerial; photographs of the entrance front and the south-west side (museesgrandest.org, rtbf.be,
musee-wurth.fr, france3-regions).
Measured above the forecourt (the ground falls 1.6 m to the back): both blocks 10.9 at the front and back, 14.0 under the
lanterns; the joining part 8.6 in front, 9.2 in the middle, 5.5 at the back;
a small open court, floor 5.4, behind the front wall of the south block. Read from a photograph: the porch roof is about 1 m thick.

`along` runs north-north-east, `out` east-south-east towards the forecourt, from the middle of the building.
"""


def draw(h):
    s = h.site(22.3, 48.41783, 7.62959)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # south block, with the open court behind its front wall
    box(-7, 3.9, -39.5, -24.4, 10.9)
    box(-7, 3.9, -24.4, 13.4, 14.0)
    box(-7, 3.9, 13.4, 26.9, 10.9)
    box(-7, 3.9, 26.9, 30.4, 5.4)
    box(-7, 3.9, 30.4, 31.1, 10.9)
    box(-7, -6.3, 26.9, 30.4, 10.9, 5.4)
    box(3.2, 3.9, 26.9, 30.4, 10.9, 5.4)
    # north block
    box(15.2, 26, -39.4, -25, 10.9)
    box(15.2, 26, -25, 13.8, 14.0)
    box(15.2, 26, 13.8, 31.1, 10.9)
    # between them: back, middle, entrance, and the roof of the porch
    box(3.9, 15.2, -34.8, -24.4, 5.5)
    box(3.9, 15.2, -24.4, 13.4, 9.2)
    box(3.9, 15.2, 13.4, 25.7, 8.6)
    box(3.9, 15.2, 25.7, 31.1, 8.6, 7.6)
    o = [(-7, -39.5), (3.9, -39.5), (3.9, -34.8), (15.2, -34.8), (15.2, -39.4), (26, -39.4), (26, 31.1), (-7, 31.1)]
    return {'o': [s.ring(o)], 'p': p, 'v': 312, 'g': [
        '.###...###.',
        '####...####',
        '####...####',
        '###########',
        '####...####',
        '####.#.####',
        '####.#.####',
        '####.#.####',
    ]}
