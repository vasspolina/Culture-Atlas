"""Monument Georges Damas Aleka ("La Concorde"), on its esplanade on the Libreville seafront (built 2024-2025): a white
gate of seven storeys on four corner piers, open through from the boulevard to the sea, with rooms in the block above.

Measured: the plan, from OpenStreetMap (way 1435653859, named for the monument, 33 by 22.5 m); the Esri aerial is older
than the building and shows only its foundations.
Published: seven storeys and a 30 m mast (Focus Groupe Média on the esplanade).
Seen: press photographs of the finished gate from the boulevard side (News-Lives, "un monument pour l'histoire") and
drone views of the works from the boulevard and from the sea (Digital News Gabon): the long faces to the road and the
sea, the opening about half the height, two lift cores standing in it.
Estimated: the height, 28 m (seven storeys of 4 m); the piers 7 m wide; the size and place of the two cores.
The mast on the roof and the eight pavilions of the esplanade are left out.
`along` runs south-south-east along the boulevard front, `out` south-west, towards the sea.
"""


def draw(h):
    s = h.site(153.9)
    part = h.part
    A, O, w, d, sill, top = 16.5, 11.25, 7.0, 7.0, 13.5, 28.0
    p = [part(s.box(a0, a1, o0, o1), 0, sill)                       # the four corner piers
         for a0, a1 in ((-A, -A + w), (A - w, A)) for o0, o1 in ((-O, -O + d), (O - d, O))]
    p += [part(s.box(-5.5, -2.5, -1.5, 1.5), 0, sill),              # the two lift cores in the opening
          part(s.box(2.5, 5.5, -1.5, 1.5), 0, sill),
          part(s.box(-A, A, -O, O), sill, top)]                     # the block above
    mark = ['###########',
            '###########',
            '#.#######.#',
            '###########',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###']
    return {'o': [s.box(-A, A, -O, O)], 'p': p, 'v': 244, 'g': mark}
