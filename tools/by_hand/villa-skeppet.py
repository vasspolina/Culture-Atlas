"""Villa Skeppet (Villa Schildt), Snäcksundsvägen 8, Ekenäs (Alvar Aalto, 1969-70), for Christine and Göran Schildt.

From photographs on Wikimedia Commons ("Villa Skeppets västra fasad.jpg", the entrance front from the drive;
"Tammisaari, Finland (54274647477).jpg", the same front from the south-west; the SLSA 1150 photographs 519, 4645 and
4647 of the entrance front and the garden side, 1970s), Esri aerial imagery, and OpenStreetMap way 455936875
(name "Villa Skeppet", the address, Wikidata Q46009900), whose outline is kept. A second OpenStreetMap way named
"Villa Schildt" (455936831, by the bay to the south-east) carries the same Wikidata id but the aerial view shows a red
tiled gabled roof there, not this house, so it is not drawn. Wikipedia's coordinates fall on way 455936875.
The house: a two-storey block of dark vertical timber at the north end of the entrance front, its upper floor jutting
over a recessed white ground floor, a white-framed bay window on it and a monopitch roof that falls away from the
front; behind the front a lower monopitch over the living room, whose dark upper wall shows above the flat roofs from
the garden; around it one storey of white-painted brick with flat roofs, and a white brick chimney. No dimensions are
published beyond the floor area (about 200 m2); all heights are estimated from the photographs (storey about 3 m;
the block's front about 8.3 m; the living-room roof about 6 m), plan positions from the mapped outline.
`along` runs north up the entrance front (the outline's west side), from its south corner; `out` runs east, into the
house, toward the garden and pond.
"""


def draw(h):
    s = h.site(347.9, 59.969987, 23.436704)
    part = h.part
    fall = 77.9                      # the monopitch roofs fall eastward, away from the entrance front
    outline = [(0.0, 0.0), (17.2, 0.0), (17.1, 6.2), (15.7, 6.2), (15.7, 8.2), (14.6, 8.2), (14.7, 13.4), (10.4, 13.4),
               (10.4, 8.2), (7.8, 8.2), (7.7, 9.7), (1.8, 9.7), (1.9, 8.3), (0.1, 8.2)]
    ring = s.ring(outline)
    p = []
    # The single storey of white brick, flat-roofed: the south wing along the front, and the arm on the garden side.
    p.append(part(s.ring([(0.0, 0.0), (9.0, 0.0), (9.0, 8.2), (7.8, 8.2), (7.7, 9.7), (1.8, 9.7), (1.9, 8.3), (0.1, 8.2)]), 0, 3.3))
    p.append(part(s.ring([(9.0, 6.2), (15.7, 6.2), (15.7, 8.2), (14.6, 8.2), (14.7, 13.4), (10.4, 13.4), (10.4, 8.2),
                          (9.0, 8.2)]), 0, 3.3))
    p.append(part(s.box(15.7, 17.1, 6.0, 6.2), 0, 3.3))
    # The living room's monopitch behind the front: high on the entrance side, its dark upper wall seen from the garden.
    p.append([[s.box(2.5, 14.6, 1.5, 9.6)], 0, 6.0, 1.2, 'skillion', fall, 0])
    # The two-storey timber block at the north end: a recessed white ground floor, the upper floor over it.
    p.append(part(s.box(9.0, 17.1, 1.3, 6.2), 0, 3.0))
    p.append([[s.box(9.0, 17.1, 0.0, 6.2)], 3.0, 8.3, 2.0, 'skillion', fall, 0])
    # The dark balcony band that runs on south over the entrance door.
    p.append(part(s.box(5.0, 9.0, 0.0, 4.0), 3.0, 4.2))
    # The white-framed bay window on the upper floor of the block.
    p.append(part(s.box(11.6, 16.4, -0.7, 0.0), 4.2, 7.5))
    # Its railing, and the white slatted screen that runs on south from the end of the white wing.
    p.append(part(s.box(5.0, 9.0, 0.0, 0.1), 4.2, 5.1))
    p.append(part(s.box(-4.0, 0.0, 0.4, 0.7), 0, 2.8))
    # The white brick chimney, rising beside the living-room roof.
    p.append(part(s.box(8.3, 9.9, 6.0, 7.6), 0, 7.4))
    mark = ['...........',
            '##.........',
            '####.......',
            '######.....',
            '###..##....',
            '###..######',
            '#######...#',
            '.##########',
            '.##.#######',
            '.##.##.####']
    # Seen from the drive, as in the photographs: the camera looks east-north-east at the entrance front.
    return {'o': [ring], 'p': p, 'v': 65, 'g': mark}
