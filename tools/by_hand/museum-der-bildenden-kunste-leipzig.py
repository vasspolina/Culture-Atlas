"""Museum der bildenden Künste Leipzig, Katharinenstraße 10 (Hufnagel Pütz Rafaelian, Berlin; competition 1997,
opened 4 December 2004).

The museum is a single glass box on the former Sachsenplatz. Its terraced galleries, light courts and cantilevers all
sit inside the skin. Since about 2017 four L-shaped corner buildings by other hands frame the block (Bernsteincarré,
the hotel, Aderholdhaus, Katharinum). They are separate buildings and are not drawn here.

OpenStreetMap (assets/buildings/museum-der-bildenden-kunste-leipzig.json, way 22734771 "Museum der Bildenden Künste")
maps the outline well: about 78.7 m north to south by 40.8 m east to west, centred on the pin. Its eight parts split
that rectangle into interlocking pieces at 0 to 18 m and 18 to 36 m, but together they fill it to 36 m, so they amount
to a plain box. That box is right. The photographs show no notch in the skin from outside: the Wikimedia Commons street
views "Leipzig, Museum der bildenden Künste.jpg" (before the corner buildings),
"Leipzig - Katharinenstraße - 10Museum der bildenden Künste 01 ies.jpg", "Leipzig - Museum der bildenden Künste
Leipzig.jpg" and "J41 180 Museum der bildenden Künste.jpg" (north entrance court), and the views from the Neues Rathaus
tower ("Leipzig (Rathausturm, Neues Rathaus) 68 ies.jpg" and "76 ies.jpg"). The tower views show a flat roof behind a
glazed rim, with low glazed strips and plant on it.

Published: height 36 m (BauNetz Wissen, "Mit einer Höhe von 36 Metern"). The plan size comes from the mapped outline.
Estimates: the rim 1 m deep (roof at 35 m), and three low roof lights, 1.4 m high, running north to south. Their number
and spacing are guesses from the distant tower views.

`along` runs north (bearing 358.6, the long west facade on Katharinenstraße) from the south-west corner; `out` runs
east, towards Reichsstraße. The camera looks north-north-east (v = 30), as from the Rathaus tower, onto the south front
that carries the lettering and the long west side.
"""


def draw(h):
    s = h.site(358.6, 51.341997, 12.375485)
    part = h.part
    L, W = 78.7, 40.8
    outline = [[[12.376044, 51.342713], [12.376072, 51.342006], [12.375485, 51.341997], [12.375455, 51.342703],
                [12.376044, 51.342713]]]
    p = []
    # The glass box, up to the roof.
    p.append(part(s.box(0, L, 0, W), 0, 35.0))
    # The glazed rim standing round the roof, 1 m deep, up to the published 36 m.
    t = 0.6
    p.append(part(s.box(0, L, 0, t), 35.0, 36.0))
    p.append(part(s.box(0, L, W - t, W), 35.0, 36.0))
    p.append(part(s.box(0, t, t, W - t), 35.0, 36.0))
    p.append(part(s.box(L - t, L, t, W - t), 35.0, 36.0))
    # Low roof lights in three strips (estimates); the plant on the roof is left out.
    for o in (10.0, 20.4, 30.8):
        p.append(part(s.box(8.0, L - 8.0, o - 2.0, o + 2.0), 35.0, 36.4, 1.0, 'gabled'))
    return {
        'o': outline,
        'p': p,
        'v': 30,
        'g': [
            '..#########',
            '.#.......##',
            '#########.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '##########.',
        ],
    }
