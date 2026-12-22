"""Cité internationale des arts, Paris: the 1965 building on Quai / Rue de l'Hôtel-de-Ville, in the Marais.

Paul Tournon, Olivier-Clément Cacoub and Ngô Viết Thụ; inaugurated 20 May 1965 on the old îlot 16, cleared in 1942.
The Montmartre site (rue Norvins) is a separate place; the pin sits on the Marais slab, so that is what is drawn.

Sources: OpenStreetMap (relation 3514193 'Cité Internationale des Arts', cadastre outlines: way 55626704, the slab
along the quai, and way 55626686, the wing running north along rue Geoffroy-l'Asnier); Wikipedia (fr, en) for
architects and date; the Commons photograph of the east end seen from the quai (PC130039, 2010).
What the photograph shows: a long concrete slab with a grid of tall windows, a ground floor set back behind pilotis,
six storeys over it and a dark set-back attic floor. Published: the footprint (cadastre, about 100 m by 16 m).
Estimated: every height (ground floor 4 m, six storeys of 3 m to 22 m, attic to 25 m, within the 25 m Paris limit
here), the 2 m ground-floor recess and the pilotis spacing, and the height of the rear wing (about 19 m), which no
photograph I saw shows.

Frame: `along` runs with the quai facade from west (rue Geoffroy-l'Asnier) to east (towards Pont Marie), bearing
118.5; `out` runs square to it, positive towards the Seine (SSW). The famous side is the quai front, so the camera
looks NNE.
"""


def draw(h):
    s = h.site(118.5)
    P = h.part
    parts = [
        P(s.box(-54, 46, -8, 6), 0, 4),            # ground floor, set back from the quai behind pilotis
        P(s.box(-54, 46, -8, 8), 4, 22),           # six storeys of studios
        P(s.box(-52.5, 44.5, -6.5, 6.2), 22, 25),  # set-back attic floor
        P(s.ring([(-54.4, -8), (-55.3, -36.5), (-35, -34.6), (-34.9, -29.2), (-38.1, -29.1),
                  (-38, -19), (-44.5, -18.9), (-44.6, -12.8), (-48.1, -12.6), (-48.1, -8)]), 0, 19),  # rear wing
    ]
    for a in range(-50, 46, 8):                    # pilotis along the quai
        parts.append(P(s.box(a - 0.35, a + 0.35, 7.2, 7.9), 0, 4))
    o = [s.ring([(-54.4, 8), (46.4, 8), (46.4, -8), (-35, -8), (-35, -34.6), (-55.3, -36.5)])]
    g = [
        "...........",
        ".#########.",
        "###########",
        "#.#.#.#.#.#",
        "###########",
        "#.#.#.#.#.#",
        "###########",
        "#.#.#.#.#.#",
        "###########",
        "#..#...#..#",
    ]
    return {'o': o, 'p': parts, 'v': 28.5, 'g': g}
