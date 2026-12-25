"""Museum Het Valkhof, Kelfkensbos 59, Nijmegen (Ben van Berkel / UNStudio, 1995-1999; envelope renewed by UNStudio,
reopened 2026 with the same massing).

Sources: the OpenStreetMap footprint (way 280668989, from the Dutch BAG register, start date 1999, 2 levels), which is
right: a long quadrilateral about 80 by 34 m, its long west side on the Kelfkensbos square; the published height of
10.5 m (UNStudio project data, repeated by architecture guides); the photograph "Front of Valkhof Museum.JPG"
(Wikimedia Commons) from the square: one long flat-roofed box of bluish-green glass bands, its upper storey carried
over a recessed, fully glazed ground floor. The renovation reglazed the facade and changed no volume.
Published: footprint (BAG), height 10.5 m. Estimated from the photograph: the ground floor 4 m high and set back about
3 m under the upper storey on the square and 2 m at the ends.
`along` runs up the square side from its south corner to its north corner (bearing 21); `out` runs away from the
square, into the building; the square front is at out = -14.
"""


def draw(h):
    s = h.site(21, 51.8466001, 5.8713867)
    part = h.part
    # The four corners of the mapped footprint, as (along, out).
    sw, nw, ne, se = (-39.6, -14.7), (41.0, -13.0), (36.9, 18.5), (-38.6, 20.7)
    outline = s.ring([sw, nw, ne, se])

    def inset(front, ends):
        """The footprint pulled in by `front` m on the square side and `ends` m at the two short ends."""
        def lerp(a, b, t):
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        t0, t1 = ends / 80.0, 1 - ends / 80.0
        f0, f1 = lerp(sw, nw, t0), lerp(sw, nw, t1)
        b0, b1 = lerp(se, ne, t0), lerp(se, ne, t1)
        f0, f1 = (f0[0], f0[1] + front), (f1[0], f1[1] + front)
        return s.ring([f0, f1, b1, b0])

    p = []
    # The glazed ground floor, recessed under the upper storey.
    p.append(part(inset(3.0, 2.0), 0, 4.0))
    # The upper storey: the long glass box over the whole footprint, to 10.5 m.
    p.append(part(outline, 4.0, 7.2))
    p.append(part(outline, 7.2, 10.5))
    # A low roof parapet line set just in from the edge (the box reads flat from the square).
    p.append(part(inset(1.0, 1.0), 10.5, 10.8))
    o = [h.mapped['o'][0]] if h.mapped else [outline]
    g = ['...........',
         '...........',
         '...........',
         '###########',
         '#.........#',
         '###########',
         '#.........#',
         '###########',
         '.#.#.#.#.#.',
         '.#########.',
         '...........']
    # The square front faces west-northwest (bearing 291); the camera looks across the square at it.
    return {'o': o, 'p': p, 'v': 111, 'g': g}
