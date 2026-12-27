"""Villa San Michele, Anacapri: the doctor Axel Munthe's white house, its sculpture loggia, the pergola and the chapel.

The museum's own site says that Munthe bought the land in 1895 and built on from a house that stood there; its photograph of
1899 or 1900 shows the long north front with the door, the six arches of the loggia and the pergola beyond. The house,
the loggia with its open court and the chapel stand on OpenStreetMap's outlines. The newer pictures are the west corner with
the higher block behind it, the loggia and the pergola from inside, and the chapel's own loggia over the Phoenician Steps
(Italian Botanical Heritage, the museum, Flickr). Estimated: all heights, scaled from the front door and from people beside
it (about 8 m to the crest at the door); the pergola's length and the number of its columns; the depth of the chapel's
loggia. The satellite view shows the house's white roofs only, the rest is under trees. The house stands on a slope, so the
loggia and the garden walk are drawn on the terrace wall that carries them.
`along` runs up the front from the door to the garden (east-north-east), `out` runs away from the front, to the south.
"""


def draw(h):
    s = h.site(67.3)
    c = h.site(113.2)              # the chapel's own axis
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', f=s):
        p.append(h.part(f.box(a0, a1, o0, o1), base, top, roof, shape))

    def arcade(a0, a1, o0, o1, n, pier, sill, spring, top, f=s):
        """A wall with n openings along its longer side."""
        box(a0, a1, o0, o1, sill[0], sill[1], f=f)
        long = a1 - a0 > o1 - o0
        size = (a1 - a0) if long else (o1 - o0)
        step = (size - pier) / n
        for i in range(n + 1):
            if long:
                box(a0 + step * i, a0 + step * i + pier, o0, o1, sill[1], spring, f=f)
            else:
                box(a0, a1, o0 + step * i, o0 + step * i + pier, sill[1], spring, f=f)
        box(a0, a1, o0, o1, spring, top, f=f)

    # The house: the western part of the front, the higher block, and the wing that runs back from it.
    p.append(h.part(s.ring([(-16.6, -7.9), (-9.8, -9.3), (-5.5, -9.3), (-5.5, -3.2), (-13.7, -3.1), (-15.9, 1.3)]), 0, 8.0))
    box(-5.5, 1.5, -9.3, 1.0, 0, 10.4)
    box(1.5, 9.0, -9.3, -1.0, 0, 8.4)
    box(-13.6, -5.5, 0.4, 1.0, 0, 3.0)                  # the wall that closes the entrance court
    # The sculpture loggia: four vaulted walks round an open court, on the terrace wall.
    box(9.0, 23.3, -9.2, 2.0, 0, 3.4)
    arcade(9.0, 23.3, -9.2, -8.6, 6, 0.9, (3.4, 4.3), 6.6, 8.2)
    arcade(22.7, 23.3, -8.6, 2.0, 4, 0.8, (3.4, 3.5), 6.6, 8.2)
    box(9.0, 11.6, -8.6, 2.0, 3.4, 8.0)
    box(11.6, 20.8, -2.0, 2.0, 3.4, 7.6)
    box(11.6, 22.7, -8.6, -5.9, 7.2, 7.9)               # the vaults over the front walk and the garden end
    box(20.8, 22.7, -5.9, 2.0, 7.2, 7.9)
    # The pergola on the garden wall: two rows of white columns and the beams on them.
    end = 53.0
    box(23.3, end, -9.2, -3.6, 0, 3.4)
    for i in range(7):
        a = 25.6 + 4.4 * i
        for o in (-8.6, -4.3):
            p.append(h.part(s.circle(a, o, 0.35, 8), 3.4, 6.3))
    box(24.6, end - 0.4, -8.9, -8.3, 6.3, 6.6)
    box(24.6, end - 0.4, -4.6, -4.0, 6.3, 6.6)
    # The chapel, and its loggia on the edge of the cliff: three arches under a round gable, an arch at each side.
    box(64.2, 73.6, -31.4, -23.7, 0, 7.6, f=c)
    box(73.6, 79.4, -31.4, -23.7, 0, 4.4, f=c)
    arcade(78.8, 79.4, -29.6, -25.5, 3, 0.5, (4.4, 4.5), 7.0, 8.2, f=c)
    box(78.7, 79.5, -31.4, -29.6, 4.4, 8.2, f=c)
    box(78.7, 79.5, -25.5, -23.7, 4.4, 8.2, f=c)
    for w, z in ((2.9, 8.7), (2.2, 9.1), (1.2, 9.4)):
        box(78.8, 79.4, -27.55 - w, -27.55 + w, 8.2 if w == 2.9 else 8.7 if w == 2.2 else 9.1, z, f=c)
    for o in (-31.4, -24.3):
        box(73.6, 75.6, o, o + 0.6, 4.4, 8.2, f=c)
        box(75.6, 78.8, o, o + 0.6, 7.0, 8.2, f=c)
    box(73.6, 78.8, -30.8, -24.3, 7.3, 7.7, f=c)
    house = s.ring([(-16.6, -7.9), (-9.8, -9.3), (end, -9.2), (end, -3.6), (23.3, -3.6), (23.3, 2.0), (9.0, 2.0), (9.0, -1.0),
                    (1.5, -1.0), (1.5, 1.0), (-15.9, 1.3)])
    # Its mark: the front with the loggia's arches, the higher block and the door.
    mark = ['......###..',
            '......###..',
            '###########',
            '#.#.#.#####',
            '#.#.#.#####',
            '#########.#',
            '#########.#']
    # From the north, as in the old photograph of the front.
    return {'o': [house, c.box(64.2, 79.4, -31.4, -23.7)], 'p': p, 'v': 150, 'g': mark}
