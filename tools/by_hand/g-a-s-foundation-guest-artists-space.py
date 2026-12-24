"""G.A.S. Lagos, the building of the G.A.S. Foundation (Guest Artists Space), 9B Hakeem Dickson Drive, off T.F. Kuboye
Road, Lekki Phase 1 / Oniru, Lagos. Designed by Elsie Owusu with Nihinlola Shonibare (NS Design Consult); built
2020 to 2021, opened 2022. Exposed concrete, after Tadao Ando by the foundation's own account.

The foundation describes three levels around a central courtyard: the ground floor holds the studio, event space and
kitchen; the first floor holds rooms for three residents; the second floor is Yinka Shonibare's own flat. Its known
side is the street front on Hakeem Dickson Drive, facing east. On the left (south) a deep concrete box is cantilevered
at first-floor level on round columns, with a terrace and a mosaic-lined pool on top of it. In the middle a gate and
passage lead into the courtyard. On the right (north) a louvred concrete box is cantilevered at second-floor level,
with a recessed first floor and a planted concrete wall (the "9B" number) at the pavement below it. Along the north
side a steel frame carries a wall of perforated concrete screen blocks about as tall as the building.

Where it stands: OpenStreetMap names Hakeen Dickson Drive (sic) but maps no building for the foundation; its building
outlines here date from 2011, before this house was built. The Google satellite tiles at zoom 20 show a flat-roofed
courtyard house on the west side of the street, 6.42790, 3.46200, with solar panels on its north range, a planted
roof strip on its west wing, a light courtyard in the middle and dark rectangles (the pool) at its south-east corner,
the only building on the street that fits the photographs. The record's pin (6.436, 3.418) is about 4.9 km west of
it, on Victoria Island; this file draws the building where it stands.

Sources: the foundation's page "G.A.S. Lagos" (guestartistsspace.com/GAS-Lagos) and its five photographs: the east
front at dusk from the street, the courtyard (a three-storey face with a first-floor glazed gallery), a view down into
the courtyard pool and pavers, the sign, and the north-east corner with the screen wall; the build update of December
2021 (courtyard, ramp, gate, second-floor windows); Esri World Imagery at zoom 19 and Google satellite at zoom 20.
No dimensions are published. Measured from the satellite tiles (about 0.15 m a pixel, so +/- 1 m): the building
31.8 m east to west by 20.4 m north to south, the north screen range 4.2 m deep, the north-east box 6 m, the courtyard
about 8 by 14 m, the pool about 12 by 3 m. Estimated from the dusk photograph (gate posts about 2.4 m): storeys of
3.6 to 3.8 m, so the first floor at 3.6 m, the second at 7.4 m, the roofs at 11.2 to 11.6 m, the screen wall 12 m.
Not seen and guessed: the heights of the west wing and the back of the south wing.

`s` is a frame at the south-west corner of the building, bearing 0: `along` runs north, parallel to the street front;
`out` runs east, toward the street. The street front is out = 31.8.
"""


def draw(h):
    s = h.site(0, 6.4278099, 3.4618539)
    part = h.part
    W = 31.8      # the street front
    p = []
    # The west wing: three storeys (Shonibare's flat on top), with a first-floor gallery on its courtyard side.
    p.append(part(s.box(0, 20.4, 0, 4.0), 0, 11.2))
    p.append(part(s.box(0, 16.2, 4.0, 6.1), 0, 7.4))
    # The low wall closing the courtyard on the south.
    p.append(part(s.box(0, 1.6, 6.1, 14.4), 0, 3.6))
    # The north range: a steel frame clad in perforated concrete screen blocks, as tall as the building.
    p.append(part(s.box(16.2, 20.4, 4.0, W), 0, 12.0))
    # The north-east block: ground floor behind the planted wall at the pavement, recessed first floor,
    # louvred second floor cantilevered toward the street and south over the entrance passage.
    p.append(part(s.box(10.2, 16.2, 14.4, W), 0, 3.6))
    p.append(part(s.box(10.2, 16.2, 14.4, 29.5), 3.6, 7.4))
    p.append(part(s.box(9.0, 16.2, 14.4, W), 7.0, 11.6))
    # The south wing: glazed ground floor set back behind the garden ...
    p.append(part(s.box(1.6, 7.6, 14.4, 29.0), 0, 3.6))
    # ... the concrete box cantilevered at first floor on round columns ...
    p.append(part(s.box(0, 7.6, 14.4, W), 3.6, 7.4))
    for a in (1.6, 6.0):
        p.append(part(s.circle(a, 30.6, 0.45, 16), 0, 3.6))
    # ... the mosaic-lined pool on its roof terrace ...
    p.append(part(s.box(4.6, 7.6, 19.0, W), 7.4, 8.3))
    # ... and a second-floor room at its back, toward the courtyard.
    p.append(part(s.box(0, 9.0, 14.4, 19.0), 7.4, 11.0))
    # Its mark: the street front, the pool terrace on columns at left, the gate, the louvred box and screen at right.
    mark = ['.....######',
            '##...##.#.#',
            '###########',
            '#####...#.#',
            '#####...###',
            '.#.#...####',
            '.#.#...####',
            '.#.#...####',
            '###########']
    outline = s.box(0, 20.4, 0, W)
    # Looking west from Hakeem Dickson Drive at the east front.
    return {'o': [outline], 'p': p, 'v': 270, 'g': mark}
