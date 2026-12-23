"""MK Gallery, 900 Midsummer Boulevard, Milton Keynes (gallery by Peter Fisher of Bremner & Fisher, 1999; extension and
remodelling by 6a architects, opened March 2019).

The gallery stands at the top of Midsummer Boulevard, against the north-east side of Milton Keynes Theatre, facing
Campbell Park across Marlborough Street. The record's pin lies on the boulevard about 170 m west of it.
Sources: the photographs on Wikimedia Commons ("MK Gallery. Photo - 6a.jpg" and geograph 5949852, both of the
park side; geograph 6091004, the 1999 entrance from the yard with the extension and its red glazed stair behind),
Esri World Imagery, OpenStreetMap way 97024384 (redrawn 2023, after the extension) and press reports of the project.
Published: the extension is a plain corrugated stainless-steel box about 15 m high. Its long north-east face has a
round window about 10 m across, the Sky Room's window toward the park. Estimated from the photographs and imagery:
the box's depth (13.5 m), the 1999 gallery's height (9.5 m), the round window's height on the face, and the red stair
drum (2.5 m radius, 13 m) standing at the box's south-east end in the yard.
The footprint is OpenStreetMap's, which shares its south-west edge with the theatre. `along` runs south-east along the
park face from its north corner; `out` runs south-west from that face toward the theatre.
"""


def draw(h):
    s = h.site(143, 52.044859, -0.748545)
    part = h.part
    p = []
    # The 1999 gallery: the low white boxes between the extension and the theatre, the entrance on the yard.
    p.append(part(s.box(0, 17.2, 13.5, 40.6), 0, 9.5))
    p.append(part(s.box(17.2, 26.8, 13.5, 15.5), 0, 9.5))
    # The 2019 extension: the steel box along the park, galleries below and the Sky Room above.
    p.append(part(s.box(0, 26.9, 0, 13.5), 0, 15.0))
    # Its round window: a thin disc set on the park face, standing a little proud so that it shows.
    for z0, z1, half in ((2.2, 3.6, 3.0), (3.6, 5.0, 4.3), (5.0, 6.4, 4.9), (6.4, 7.8, 5.0), (7.8, 9.2, 4.9),
                         (9.2, 10.6, 4.3), (10.6, 12.0, 3.0)):
        p.append(part(s.box(13.0 - half, 13.0 + half, -0.3, 0.2), z0, z1))
    # The red glazed spiral stair, a drum at the box's south-east end, in the yard.
    p.append(part(s.circle(28.6, 10.5, 2.5, 20), 0, 13.0))
    o = s.ring([(0, 0), (26.9, 0), (26.8, 15.6), (17.2, 15.5), (17.2, 40.6), (0, 40.6)])
    # Its mark: the steel box from the park, the round window on its long face.
    mark = ['...........',
            '###########',
            '####...####',
            '###.....###',
            '##.......##',
            '##.......##',
            '###.....###',
            '###########',
            '###########']
    # From Campbell Park: the camera looks south-west at the round window.
    return {'o': [o], 'p': p, 'v': 233, 'g': mark}
