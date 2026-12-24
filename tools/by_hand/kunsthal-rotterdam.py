"""Kunsthal Rotterdam, Westzeedijk 341, on the dike between the Maasboulevard and the Museumpark (OMA: Rem Koolhaas
with Fuminori Hoshino, built 1991, opened 1 November 1992).

A flat, nearly square box about 60 by 60 m, set into the dike. A public ramp runs through it from the Westzeedijk
down to the Museumpark, and the building has one tall, narrow tower as its single vertical accent. On the dike side
the building rises one storey above the road. It has a long canopy and a glazed hall under an orange steel beam on
the roof edge, and travertine and the lattice tower at the west end. On the park side it shows its full height: a
travertine band over a glazed ground floor, with the ramp entrance in the middle. Behind the parapet at the east end a
pale metal roof rises above the main roof.

Sources: the OpenStreetMap outline (way 998773832, "KunstHAL", height 12), which matches the published square and
leaves a notch on the dike side where the ramp comes in; its parts for the tower (height 25), the canopy roof (12 m)
and the deck under it (4.2 m). Photographs on Wikimedia Commons: "Kunsthal Rotterdam.JPG" (the Westzeedijk front from
the south-east), "KunsthalRotterdam2019.jpg" and "Rotterdam kunsthal achterzijde.jpg" (the park front),
"Rotterdam kunsthal westzijde1.jpg" (the west side and cafe) and "Kunsthal Rotterdam 2011.JPG" (the canopy and deck
over the service road). Wikipedia (nl): the 6 m height difference the ramp bridges.

Published: the 6 m difference between the dike and the park. Heights here are measured from the park, the low side.
OpenStreetMap: plan, the tower at 25 m, the canopy and deck. Estimated from the photographs: the main roof at 12.5 m
(OpenStreetMap gives 12), the orange beam 1.5 m high on the roof edge of the dike front, east of the ramp, and the
raised east roof, its size and position estimated, rising from 12.5 to 15.5 m.

`along` runs east-north-east (bearing 62), parallel to the Westzeedijk; `out` runs south-south-east, towards the
dike and the river. The origin is the pin. The park front is at out = -29.5, the Westzeedijk front at out = 22 to
30.5, the west front at along = -30 and the east front at along = 30. The pin stands inside the building.
"""

OUTLINE = [[4.4728438, 51.9109117], [4.4728935, 51.9109276], [4.473065, 51.9109826], [4.4731464, 51.9110087],
           [4.4736178, 51.9111599], [4.4738519, 51.9108811], [4.4738824, 51.9108448], [4.4739533, 51.9107603],
           [4.4739836, 51.9107242], [4.4735208, 51.9106086], [4.4735191, 51.9106107], [4.4734874, 51.9106013],
           [4.4734442, 51.910653], [4.4734308, 51.9106689], [4.4733898, 51.9106573], [4.4733486, 51.9106457],
           [4.4734057, 51.910578], [4.4734194, 51.9105604], [4.4734672, 51.9105046], [4.4732451, 51.9104333],
           [4.4731846, 51.9105043], [4.473181, 51.9105092], [4.4731705, 51.9105228], [4.4731505, 51.9105465],
           [4.4731381, 51.9105612], [4.4731249, 51.9105773], [4.4730998, 51.9106072], [4.4730865, 51.9106229],
           [4.4730174, 51.9107052], [4.4728438, 51.9109117]]

ROOF = 12.5


def draw(h):
    s = h.site(62)
    P = h.part
    parts = []
    # the box: the enclosed halls, everything north of the canopy strip, with the ramp's notch on the dike side
    box = s.ring([(-30.0, -29.5), (30.0, -29.5), (30.0, 22.0), (-4.4, 22.0), (-4.4, 21.8), (-6.8, 21.7),
                  (-6.8, 13.3), (-13.0, 13.0), (-13.0, 30.5), (-30.0, 30.5)])
    parts.append(P(box, 0, ROOF))
    # the canopy strip on the Westzeedijk front, east of the ramp: deck over the service road, roof slab above
    parts.append(P(s.box(-13.0, 30.0, 22.0, 35.5), 3.5, 4.2))
    parts.append(P(s.box(-4.4, 30.0, 22.0, 30.5), 11.3, ROOF))
    # the ramp's notch: the canopy over the ramp entrance
    parts.append(P(s.box(-13.0, -4.4, 22.0, 30.5), 11.3, ROOF))
    # posts under the canopy edge
    for a in (2.0, 12.0, 22.0):
        parts.append(P(s.box(a - 0.3, a + 0.3, 29.7, 30.3), 4.2, 11.3))
    # the orange steel beam on the roof edge of the dike front
    parts.append(P(s.box(-4.4, 30.0, 27.5, 29.0), ROOF, ROOF + 1.5))
    # the lattice tower with the KUNSTHAL sign (OpenStreetMap: 25 m)
    parts.append(P(s.box(-20.5, -15.8, 2.2, 15.4), ROOF, 25.0))
    # the raised pale roof at the east end, rising towards the east front
    parts.append(P(s.box(12.0, 30.0, -22.0, 8.0), ROOF, ROOF + 3.0, 3.0, 'skillion'))
    # rooftop plant box near the middle of the park front (seen in the photographs)
    parts.append(P(s.box(-2.0, 1.5, -24.0, -20.5), ROOF, ROOF + 1.8))
    return {
        'o': [OUTLINE],
        'p': parts,
        'v': 325,
        'g': [
            '..##.......',
            '..##.......',
            '..##.......',
            '..##.......',
            '..##..#####',
            '###########',
            '#....#.#.#.',
            '#....#.#.#.',
            '###########',
        ],
    }
