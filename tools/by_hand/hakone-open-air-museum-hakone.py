"""The Hakone Open-Air Museum, Ninotaira, Hakone, Kanagawa: its Main Gallery (本館ギャラリー). The museum opened in 1969,
and its grounds were laid out by the sculptor Takeyoshi Inoue (museum's "about" page).

The record stands for a 70,000 m² sculpture park with four indoor halls: the Main Gallery, the Picasso Pavilion, the
Art Hall and the Multi Hall. The pin lies on the lawn about 35 m south-east of the Main Gallery, which is the gallery
nearest to it, and the model draws that building. The Picasso Pavilion (about 180 m east) is not drawn.

The building is a closed concrete box, its board-marked walls cut by one narrow vertical slot. It sits on a recessed,
fully glazed ground floor under a thin dark fascia. A low concrete wall runs out from one side; its line is not
established, so it is not drawn. Photographs seen:
the museum's own two photographs on its "about" page (the exterior from the paved forecourt with its curved steps,
and the glazed lower gallery looking out to the lawn). The museum describes the building as two floors and a
mezzanine. The upper floor is reached by an outside ramp.

Outline: OpenStreetMap way 534392192 "Main Gallery", about 17 m east to west and 25 m north to south, with a notch
at its south-east corner. It is used as it is. Estimated: every height. The glazed floor is drawn at 4.5 m and the
box's top at 16 m, scaled from the photograph by the box's width. Which part of the outline the box covers is also
estimated: the photograph shows the glazed floor running on past the box on one side, so the box is drawn on the
northern 19 m. Where the slot sits is read from the photograph.

Frame: h.site(0) at the pin: `along` runs north, `out` runs east, in metres.
"""

OUTLINE = [[139.0518021, 35.2447751], [139.0519891, 35.2447748], [139.0519888, 35.2446289], [139.0519419, 35.244629],
           [139.0519417, 35.2445533], [139.0518017, 35.2445535], [139.0518021, 35.2447751]]


def draw(h):
    s = h.site(0)
    P = []
    # the glazed ground floor on the whole mapped outline
    P.append(h.part(OUTLINE, 0, 4.5))
    # the concrete box above it, on the northern part, set in a little from the glass line's outer edge
    n0, n1, w, e = 36.0, 55.0, -26.0, -9.3
    slot = -16.5          # the narrow vertical slot on the south face, from photographs
    P.append(h.part(s.box(n0 + 0.6, n1, w, slot - 0.4), 4.5, 16.0))
    P.append(h.part(s.box(n0 + 0.6, n1, slot + 0.4, e), 4.5, 16.0))
    P.append(h.part(s.box(n0 + 1.4, n1, slot - 0.4, slot + 0.4), 4.5, 16.0))
    # the thin dark fascia over the glazing where the glass runs on past the box
    P.append(h.part(s.box(30.0, n0 + 0.6, -26.0, -13.0), 4.0, 4.8))
    return {
        'o': [OUTLINE],
        'p': P,
        'v': 315,
        'g': [
            '...........',
            '..#######..',
            '..###.###..',
            '..###.###..',
            '..###.###..',
            '..###.###..',
            '..#######..',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '...........',
        ],
    }
