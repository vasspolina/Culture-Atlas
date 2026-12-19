"""The Fitzwilliam Museum, Trumpington Street, Cambridge (Founder's Building: George Basevi, 1837 to 1843, completed
by C. R. Cockerell, entrance hall by E. M. Barry, 1875; Marlay wing 1921 to 1924; Courtauld galleries 1926 to 1931;
Henderson gallery 1936; David Roberts's extensions 1963 to 1975; the glazed Courtyard infill by John Miller and
Partners, 2002 to 2004).

Sources: OpenStreetMap's outline (way 5649709, one flat block, kept here as the outline and for every position);
Esri satellite imagery; the Historic England list entry (1126276) as quoted by British Listed Buildings for the plan
(Founder's Building rectangular, at the north-west end; the later wings round an irregular court to the south-east;
a thirteen-bay Corinthian colonnade between narrow pavilions on the north-east front, its centre brought forward as
an octastyle portico under a pediment, with an attic over the staircase hall behind it; the Courtauld pavilion
with a tall round-arched window); photographs on Wikimedia Commons ("FitzwilliamMuseum.jpg", the front from the
north; geograph 6887661 and 3334260, the south-east corner and the front from Trumpington Street; geograph 7980099,
the Courtauld front and its pavilion seen from the south across the lawn; "Outside the Fitz", geograph 4808885).

Published: the bay counts and the order of the parts, nothing in metres. Measured from the outline (which the
satellite view confirms, about 5 m off the imagery): the Founder's Building 44 by 41 m with its front 51 m between
the outer pedestals, the portico 21 m wide; the later block about 46 by 66 m behind a lawn 27 m wide.
Estimated from the photographs: the plinth 2.5 m, the columns 11 m, the cornice 16.5 m and the parapet 18 m; the
pediment to 20.3 m; the pavilions' attics to 20.8 m; the attic over the staircase hall to 23 m; the Courtauld
pavilion 13 m, the galleries along the street 9 m, the other wings 10 to 12 m, the Marlay wing 8.5 m.

`along` runs south-east down Trumpington Street (139 degrees) and `out` runs square to it away from the street,
so the colonnade stands at out = -15 and the back of the Founder's Building at out = 22.7; along = 0 is the pin,
on the lawn between the Founder's Building (along -60 to -16) and the later galleries (along 8 to 62).
"""


def draw(h):
    s = h.site(139, 52.19993, 0.1199)
    part = h.part
    p = []

    def gable(ring, base, top):
        """A roof whose ridge runs across the long side (the portico's, pediment to the street)."""
        return [[ring], base, top, top - base, 'gabled', None, 1]

    # --- The Founder's Building ---
    # The plinth under the whole front, out to the pedestals at the street.
    p.append(part(s.box(-64.6, -13.0, -18.7, -12.0), 0, 2.5))
    # The body behind the colonnade, to its parapet.
    p.append(part(s.box(-60.3, -16.5, -12.0, 22.7), 0, 18.0))
    # Low glazed lanterns over the upper galleries round three sides of the roof.
    p.append(part(s.box(-58.0, -51.0, -8.0, 20.0), 18.0, 19.4, 1.4, 'hipped'))
    p.append(part(s.box(-26.0, -19.0, -8.0, 20.0), 18.0, 19.4, 1.4, 'hipped'))
    p.append(part(s.box(-51.0, -26.0, 12.0, 20.0), 18.0, 19.4, 1.4, 'hipped'))
    # The two end pavilions, each with a stepped attic.
    for a0, a1 in ((-63.0, -56.8), (-20.4, -14.2)):
        p.append(part(s.box(a0, a1, -17.4, -12.0), 2.5, 16.5))
        p.append(part(s.box(a0 + 0.2, a1 - 0.2, -17.2, -12.0), 16.5, 19.0))
        p.append(part(s.box(a0 + 0.9, a1 - 0.9, -16.4, -12.5), 19.0, 20.8))
    # The thirteen-bay colonnade: fourteen columns, the middle eight brought forward as the portico.
    for i in range(14):
        a = -56.0 + 2.68 * i
        o = -17.6 if 3 <= i <= 10 else -15.2
        p.append(part(s.circle(a, o, 0.6, 12), 2.5, 13.5))
    # The entablature over the colonnade, and over the portico.
    p.append(part(s.box(-56.8, -20.4, -16.0, -12.0), 13.5, 16.5))
    p.append(part(s.box(-49.2, -28.0, -18.7, -16.0), 13.5, 16.5))
    # The pediment, facing the street.
    p.append(gable(s.box(-49.2, -28.0, -18.7, -12.0), 16.5, 20.3))
    # The attic over the staircase hall, rising behind the pediment.
    p.append(part(s.box(-48.0, -29.5, -12.0, 10.0), 16.5, 21.6))
    p.append(part(s.box(-47.0, -30.5, -11.0, 9.0), 21.6, 23.0))
    # Stair and pedestals on the side towards the lawn.
    p.append(part(s.box(-17.0, -13.0, -10.0, 3.0), 0, 2.5))

    # --- The later galleries ---
    # The Marlay wing, set back behind the lawn, with its glazed roof.
    p.append(part(s.box(-16.5, 12.3, 9.5, 18.4), 0, 8.5))
    p.append(part(s.box(-15.5, 11.3, 10.5, 17.4), 8.5, 10.0, 1.5, 'gabled'))
    p.append(part(s.box(5.3, 13.6, 18.4, 25.5), 0, 8.5))
    # The Courtauld pavilion on the street corner, with its tall arched window.
    p.append(part(s.box(13.6, 27.8, -9.0, 4.0), 0, 13.0))
    # The galleries along the street front, two skylit ranges.
    p.append(part(s.box(27.8, 52.7, -6.8, 6.0), 0, 9.0))
    p.append(part(s.box(28.5, 52.0, -6.0, 5.2), 9.0, 10.5, 1.5, 'hipped'))
    p.append(part(s.box(13.6, 54.2, 4.0, 17.0), 0, 10.5))
    p.append(part(s.box(14.5, 53.3, 5.0, 16.0), 10.5, 12.0, 1.5, 'hipped'))
    # The north-west range beside the Marlay wing, two storeys.
    p.append(part(s.box(8.2, 16.0, 17.0, 45.9), 0, 11.5))
    # The court with John Miller's glazed roof.
    p.append(part(s.box(16.0, 45.0, 17.0, 38.0), 0, 11.0))
    p.append(part(s.box(16.5, 44.5, 17.5, 37.5), 11.0, 13.0, 2.0, 'hipped'))
    # David Roberts's south-east wing, closing the court, with the entrance on the lawn.
    p.append(part(s.box(45.0, 54.2, 17.0, 41.1), 0, 11.0))
    p.append(part(s.box(52.7, 55.0, -0.4, 11.7), 0, 4.0))
    p.append(part(s.box(54.2, 61.4, 39.2, 41.1), 0, 4.0))
    # The south-west range (Courtauld and Roberts's square extension), stepping back to the south-east.
    p.append(part(s.box(13.5, 52.4, 38.0, 50.3), 0, 10.5))
    p.append(part(s.box(26.8, 52.4, 50.3, 54.1), 0, 10.5))
    p.append(part(s.box(37.3, 52.4, 54.1, 56.7), 0, 10.5))

    # The ground as OpenStreetMap outlines it (the Founder's Building and the later block, joined by the Marlay wing).
    corners = [(-51.4, -15.9), (-51.4, -18.6), (-39.9, -18.7), (-26.2, -18.7), (-26.2, -16.0), (-19.9, -16.0),
               (-19.9, -17.3), (-13.7, -17.3), (-13.7, -15.4), (-13.0, -15.4), (-13.0, -10.0), (-13.8, -10.0),
               (-13.8, -8.2), (-17.0, -8.2), (-17.0, 0.9), (-15.6, 3.1), (-15.6, 9.5), (15.3, 9.5), (15.3, -2.3),
               (13.6, -3.0), (13.6, -7.1), (15.0, -9.1), (25.7, -9.0), (27.8, -7.5), (27.8, -6.9), (52.7, -6.7),
               (52.6, -0.4), (54.2, -0.4), (54.1, 7.6), (55.0, 7.6), (55.0, 11.7), (54.2, 11.7), (54.2, 39.2),
               (59.7, 39.2), (61.6, 40.1), (61.2, 41.2), (52.4, 41.1), (52.4, 56.7), (37.3, 56.7), (37.3, 54.2),
               (26.8, 54.1), (26.8, 50.3), (13.5, 50.3), (13.5, 45.9), (8.2, 45.9), (8.2, 32.2), (9.0, 32.3),
               (9.0, 25.5), (5.3, 25.5), (5.3, 18.5), (-16.5, 18.4), (-16.5, 22.8), (-60.3, 22.7), (-60.3, -7.4),
               (-64.0, -7.4), (-64.0, -9.5), (-64.6, -9.5), (-64.6, -15.6), (-64.1, -15.6), (-64.1, -17.4),
               (-57.3, -17.4), (-57.3, -15.9)]
    # Its mark: the portico, the attic over its pediment, the columns on their plinth.
    mark = ['....###....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from Trumpington Street, a little to the south-east, as in the photographs: the camera looks west-south-west.
    return {'o': [s.ring(corners)], 'p': p, 'v': 235, 'g': mark}
