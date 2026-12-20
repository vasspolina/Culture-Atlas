"""National Gallery of Kosovo (Galeria Kombetare e Kosoves), rruga Agim Ramadani, Pristina.

A low stone building of about 1935, put up as a barracks of the Yugoslav army, later the museum of the 1941-1945 war,
a library (1955-1981), and adapted as an exhibition hall by the architect Agush Beqiri in 1982-1983; the gallery has
held it since the 1990s. The gallery has the whole building: it stands alone on a lawn west of the Aktash towers.

Sources: the OpenStreetMap outline (way 124916224, "Galeria e Arteve te Kosoves", no heights), which is a clean
rectangle of 33.7 by 18 m and is kept as it is; the Wikipedia article (dates, the facade of stone from the Peja area);
one photograph, Wikimedia Commons "Pristina - The Kosova Art Gallery.JPG", taken from the south-west across the lawn,
with the Aktash tower behind. It shows two storeys: a ground floor of grey rubble stone, an upper floor that is white
with dark vertical battens over the north two thirds and stone with framed square windows over the south third, a
flat canopy over the entrance in the west front, and a very low-pitched roof with a deep, thick eave all round.

Published: nothing in metres. Estimated from the photograph: walls 7.2 m (two storeys of about 3.6 m), the eave
overhanging about 1 m, the roof rising to 8.6 m; the canopy at 3.2 to 3.6 m, about 5 m wide and 2.5 m deep.

`along` runs north-north-east (bearing 9) up the long west front from the south-west corner; `out` runs east, into
the building, so the west front, with the entrance, is at out = 0 and the east wall at out = 18. The pin stands on
the building.
"""

L, W = 33.7, 18.0


def draw(h):
    s = h.site(9, 42.6569231, 21.1638812)
    walls = s.box(0, L, 0, W)
    parts = [
        h.part(walls, 0, 7.2),
        h.part(s.box(-1, L + 1, -1, W + 1), 7.2, 7.8),            # the deep eave
        h.part(s.box(-1, L + 1, -1, W + 1), 7.8, 8.6, 0.8, 'hipped'),
        h.part(s.box(12.5, 17.5, -2.5, 0), 3.2, 3.6),              # the entrance canopy
    ]
    return {
        'o': [walls],
        'p': parts,
        'v': 99,
        'g': [
            '###########',
            '.#.#.#.####',
            '.#.#.#.#.##',
            '.#########.',
            '.######.##.',
            '.#####..##.',
        ],
    }
