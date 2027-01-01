"""Mary and Leigh Block Museum of Art, 40 Arts Circle Drive, Northwestern University, Evanston, Illinois.

The museum's own wing on the Arts Circle, rebuilt in 2000 (Dirk Lohan): a two-storey box of limestone with a front of
glass and metal sunshades towards the circle, its upper floor carried on round columns over an open passage at the
north end. It is joined at the back and the south end to the university's theatre centre (the Wirtz Center), which is
another building and is not drawn.

Sources: OpenStreetMap maps the museum inside the theatre centre's outline (way 330371516); the front line and the two
ends are taken from it, the back from the Esri aerial, where the museum's dark roofs stand apart from the theatre's
white ones. Photographs of the glass front with the museum's name on it (maps.northwestern.edu, wnurnews.org,
blockmuseum.northwestern.edu).
Heights are read from the photographs by the entrance doors and the two storeys, none is published: parapet 10.5,
passage under the north end 5.2. Estimated: the raised roof in the middle (13.5, from its shadow on the aerial) and
how far back the open passage runs.
Left out: sunshades, roof machinery.

`along` runs north-north-west along the glass front (bearing 341), `out` runs towards the Arts Circle.
"""


def draw(h):
    s = h.site(341, 42.0524, -87.6727)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    box(-12.8, 17, -8, 8.8, 10.5)
    box(17, 31, -8, -2, 10.5)
    # upper floor over the passage at the north end, on two columns
    box(17, 31, -2, 8.8, 10.5, 5.2)
    for a in (23.5, 30):
        p.append(h.part(s.circle(a, 7.8, 0.45, 10), 0, 5.2))
    # back of the box, and the raised roof in the middle
    box(-12.8, 1, -17, -8, 10.5)
    box(1, 10, -17, -1, 13.5)
    p.append(h.part(s.ring([(10, -8), (10, -17.5), (14, -17.5), (30, -11.3), (31, -8)]), 0, 10.5))
    o = [(-12.8, 8.8), (31, 8.8), (31, -8), (30, -11.3), (14, -17.5), (-12.8, -17)]
    return {'o': [s.ring(o)], 'p': p, 'v': 251, 'g': [
        '###########',
        '#.........#',
        '###########',
        '#.........#',
        '########..#',
        '#......#..#',
        '########.##']}
