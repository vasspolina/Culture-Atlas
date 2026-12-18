"""Whitney Museum of American Art, 99 Gansevoort Street (Renzo Piano Building Workshop with Cooper Robertson, 2015).

OpenStreetMap outlines the building rightly, between the High Line and West Street, but gives it no parts, so it stood
as one block of eight levels. Here the outline is kept and the massing is drawn from photographs (Wikimedia Commons:
"Whitney Museum of American Art (49051573133).jpg" from West Street and Gansevoort Street, "Whitney Museum and end of
High Line.jpg" from under the High Line, "The Whitney Museum, New York City in 2015.JPG" from the High Line): a glazed
lobby set back at the ground; the fifth-floor gallery as a long box that overhangs the entrance plaza at the east end;
on it a tall block to the west, sheer to the river and to the north, its south face leaning back; east of that the
terraces stepping down towards the High Line, with their steel decks and the outside stair; a concrete core on the
north side. Published: nine storeys, eight of them public, and the plan, which is the mapped outline (about 83 m along
Gansevoort Street, up to 39 m deep). Every height is an estimate from the photographs and the storey count: the
overhang's underside 17 m, the fifth-floor box to 28 m, the terraces at 28, 35 and 42 m, the roof 48 m, the core 54 m.
`along` runs west along Gansevoort Street from the building's south-east corner by the High Line to West Street
(0 to 82.6); `out` runs north, away from the street (0 to about 39).
"""


def draw(h):
    s = h.site(272.5, 40.739445, -74.008477)
    part = h.part
    W = 82.6                       # the west face, on West Street

    def west(a0, o0, a1=W, north=38.6):
        """A block that runs west from a0 to a1 and north from o0 to the back, with the cut corner on West Street."""
        cut = [(a1, o0), (a1, 15.1), (67.8, north)] if a1 > 67.8 else [(a1, o0), (a1, north)]
        return s.ring([(a0, o0)] + cut + [(a0, north)])

    p = []
    # The ground: the glazed lobby, set back under the floors above; the plaza at the east end is left open.
    p.append(part(west(26, 5, 78, 36), 0, 8.0))
    # Three slender columns under the overhang.
    for a, o in ((6, 4), (16, 4), (6, 21)):
        p.append(part(s.box(a - 0.5, a + 0.5, o - 0.5, o + 0.5), 0, 17.0))
    # The second to fourth floors: the body, a little inside the box above.
    p.append(part(west(24, 2, 80), 8.0, 17.0))
    # The fifth-floor gallery: one long box, overhanging the plaza at the east end, glazed to east and west.
    p.append(part(s.box(0, 26, 0, 25.3), 17.0, 28.0))
    p.append(part(s.ring([(24.5, 0), (W, 0), (W, 15.1), (67.8, 38.9), (34.3, 38.5), (34.2, 40.4), (24.5, 40.0)]), 17.0, 28.0))
    # The tall block to the west: sheer to the river and to the north, its south face leaning back, drawn as five steps.
    for i in range(5):
        p.append(part(west(36, 2.0 + 1.8 * i), 28.0 + 4 * i, 32.0 + 4 * i))
    # The terraces, stepping down eastwards to the High Line: two set-back storeys with the roof of each a terrace.
    p.append(part(s.box(24.6, 36, 6, 38), 28.0, 35.0))
    p.append(part(s.box(30, 36, 10, 38), 35.0, 42.0))
    # Their steel decks, standing out to the east on posts, and the outside stair that joins them.
    for a0, z in ((13, 34.4), (19, 41.4)):
        p.append(part(s.box(a0, a0 + 11.6, 12, 24), z, z + 0.6))
        for o in (12.4, 23.6):
            p.append(part(s.box(a0, a0 + 0.5, o - 0.3, o + 0.3), 28.0, z))
    p.append(part(s.box(11, 13, 16, 20), 28.0, 42.0))
    # The concrete core on the north side, above the roof, and the plant on the roof.
    p.append(part(s.box(44, 56, 30, 38.5), 28.0, 54.0))
    p.append(part(s.box(42, 74, 13, 28), 48.0, 51.0))
    # Its mark: seen from Gansevoort Street, the leaning tall block to the left, the terraces stepping down to the
    # right, the long fifth floor overhanging the open plaza.
    mark = ['.###.......',
            '.####......',
            '.#####.....',
            '.######.#..',
            '.########..',
            '###########',
            '###########',
            '.#######...',
            '.#######.#.',
            '.#######.#.']
    # Seen from Gansevoort Street by the High Line: the camera looks north-west at the overhang and the terraces.
    return {'o': h.mapped['o'], 'p': p, 'v': 320, 'g': mark}
