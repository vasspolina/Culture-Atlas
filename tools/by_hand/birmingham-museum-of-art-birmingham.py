"""Birmingham Museum of Art, Birmingham, Alabama: 2000 Reverend Abraham Woods Jr Boulevard (formerly 8th Avenue North).

The Oscar Wells Memorial Building by Warren, Knight & Davis opened in 1959; galleries were added on the west wing in 1965,
an east wing in 1967, rebuilt to three storeys in 1974, a second entrance and conservation wing in 1979-80, and Edward
Larrabee Barnes (with KPS Group) renovated and enlarged it in 1993, with the tall grey north entrance block off the west
wing and the Charles W. Ireland Sculpture Garden to the north.

Sources: the OpenStreetMap outline (way 1360138469, "Birmingham Museum of Art", 2 levels), which matches the building on
Esri aerial imagery and is kept here as it stands; Wikipedia for the dates; Commons photographs of the boulevard front
(BMA-2010-screen.jpg: white stone pavilions either side of a dark granite entrance tower with a flat canopy, low wings
beyond) and of the north entrance (BhmmaIMG_0496.JPG: a tall plain grey box over a lower stone base). No heights are
published: all heights are estimated from those photographs against the 4 m canopy and the people (low wings 7.5 to 9 m,
front pavilions 11 m, entrance tower 13 m, Barnes west block and the three-storey east wing about 13 to 14 m). The
sculpture garden lies outside the mapped outline and is not drawn.

Frame: `along` runs at bearing 60, with the boulevard front (west-south-west to east-north-east); `out` is positive
towards the boulevard (south-south-east). The front faces bearing 150, so the camera looks along 330.
"""

# the mapped outline, as (along, out) in metres from the pin at bearing 60
OUTLINE = [(-32.5, -15.4), (-28.8, -15.4), (-6.2, -15.3), (22.6, -15.1), (23.4, -15.6), (29.6, -15.5), (29.6, -21.4),
           (34.4, -21.3), (34.3, -15.8), (52.5, -15.7), (52.5, -5.0), (54.0, -5.0), (53.9, 1.5), (51.7, 1.5), (51.7, 6.7),
           (53.4, 6.7), (53.4, 12.3), (50.1, 12.3), (50.1, 13.6), (39.7, 13.6), (39.7, 17.1), (31.5, 17.1), (31.5, 15.5),
           (23.2, 15.5), (23.2, 17.5), (15.3, 17.5), (15.3, 13.3), (4.8, 13.3), (4.8, 15.2), (-8.3, 15.2), (-8.3, 13.2),
           (-19.4, 13.2), (-19.4, 16.8), (-26.6, 16.8), (-26.6, 15.2), (-28.7, 15.2), (-28.7, 18.8), (-31.3, 18.8),
           (-33.8, 18.9), (-33.8, 15.5), (-35.6, 15.5), (-35.6, 17.1), (-43.6, 17.1), (-43.6, 13.3), (-54.4, 13.3),
           (-54.4, 5.9), (-62.4, 5.9), (-62.4, -13.1), (-60.3, -13.1), (-60.3, -15.1), (-62.2, -15.1), (-62.1, -48.8),
           (-35.7, -48.7), (-32.4, -48.6), (-32.5, -38.4), (-31.6, -37.4), (-30.8, -36.4), (-30.2, -35.0), (-29.7, -34.2),
           (-29.5, -33.2), (-29.4, -32.1), (-29.4, -30.8), (-29.6, -29.3), (-30.2, -28.0), (-30.9, -26.8), (-31.6, -25.8),
           (-32.5, -25.0)]


def draw(h):
    s = h.site(60)
    P = h.part
    outline = s.ring(OUTLINE)
    p = [P(outline, 0, 7.5)]                                        # the low gallery storey over the whole footprint
    # Barnes's west block: tall grey box with the north entrance; the curved garden wall on its east side
    west = [q for q in OUTLINE if q[0] <= -29 and q[1] <= -15]
    p.append(P(s.ring(west), 0, 13.5))
    p.append(P(s.ring([(-62.4, -15.1), (-32.5, -15.4), (-32.5, 13.3), (-54.4, 13.3), (-54.4, 5.9), (-62.4, 5.9)]), 0, 12))
    p.append(P(s.box(-60, -40, -46, -24), 13.5, 15))                # its raised centre (the dark roof panel)
    # the Oscar Wells Memorial front: two white pavilions, the dark granite entrance tower, the canopy
    p.append(P(s.box(-43.6, -35.6, 4, 17.1), 0, 11))
    p.append(P(s.box(-35.6, -26.6, 2, 15.5), 0, 13))
    p.append(P(s.box(-26.6, -19.4, 4, 16.8), 0, 11))
    p.append(P(s.box(-33.8, -28.7, 15.5, 18.9), 3.6, 4.4))
    # the middle galleries and the 1979-80 front pavilions
    p.append(P(s.box(-32.5, 15.3, -15.3, 13.2), 0, 9))
    p.append(P(s.box(15.3, 23.2, 4, 17.5), 0, 10.5))
    p.append(P(s.box(23.2, 31.5, 4, 15.5), 0, 9))
    p.append(P(s.box(31.5, 39.7, 4, 17.1), 0, 10.5))
    # the three-storey east wing of 1974
    p.append(P(s.ring([(29.6, -21.4), (34.4, -21.3), (34.3, -15.8), (52.5, -15.7), (52.5, -5.0), (54.0, -5.0),
                       (53.9, 1.5), (51.7, 1.5), (51.7, 6.7), (53.4, 6.7), (53.4, 12.3), (50.1, 12.3), (50.1, 13.6),
                       (29.6, 13.6)]), 0, 13.5))
    p.append(P(s.box(38, 48, -12, 0), 13.5, 15.5))                  # rooftop plant and skylight housing
    mark = [
        '...........',
        '....###....',
        '.##.###.##.',
        '.##.#.#.##.',
        '.##.#.#.##.',
        '###.#.#.###',
        '###########',
        '###.###.###',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 330, 'g': mark}
