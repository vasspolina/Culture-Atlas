"""Centre culturel provincial Pomémie, route de Pomémie, Koné (a colonial house of the Province Nord, a cultural centre
since 2005; restructured and extended 2011 to 2014).

The old house at the end of the path of carved posts: a white upper storey with round windows under a hipped metal
roof, standing inside a ground-floor veranda that runs all round it on posts.

Sources: Esri's aerial (zoom 18, the closest offered; blurred, so the plan can be 3 m out) for the square of the
veranda roof and the path that runs to it from the road; OpenStreetMap maps no building here. Photographs of the front
along the path and from the garden (nouvellecaledonie.travel, New Caledonia Tourism's Facebook page). The modern hall
behind the house is not drawn: no photograph seen places it.
Heights: none published. Counted in the photographs: two storeys, the veranda's eaves at the height of its posts (3 m,
door beside them), the upper storey's eaves about 6.5 m, ridge about 8.6. The upper storey's width is 0.7 of the
veranda's in two photographs; its depth is estimated.

`along` runs east from the middle of the house, -21.068066, 164.885597; `out` runs south, towards the path.
"""


def draw(h):
    s = h.site(90, -21.068066, 164.885597)
    veranda = s.box(-8.5, 8.5, -8.5, 8.5)
    p = [h.part(veranda, 0, 3.8, 0.8, 'hipped'),
         h.part(s.box(-5.8, 5.8, -4.8, 4.8), 0, 8.6, 2.1, 'hipped')]
    return {'o': [veranda], 'p': p, 'v': 0, 'g': [
        '..#######..',
        '.#########.',
        '.#########.',
        '.#.#.#.#.#.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#']}
