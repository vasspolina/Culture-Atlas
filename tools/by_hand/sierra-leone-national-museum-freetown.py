"""Sierra Leone National Museum, Siaka Stevens Street at the Cotton Tree, Freetown.

Two buildings in one yard. By the crossing stands the first museum, a single storey under a broad hipped roof with a
small gablet at the top of each end (opened by the Sierra Leone Society in 1957). Behind it stands the extension opened
in 1987, two storeys under a pale hipped roof. From photographs of the old building from the crossing (Flickr) and from
the street (sierraleoneheritage.org), a street view with both roofs (Wikimedia Commons, from Mapillary), the
extension's front (momaa.org) and Esri's aerial view. The plans are OpenStreetMap's outlines, which fit the aerial.
Heights are estimates from doors and storeys. The small sheds in the yard are left out: no photograph shows them.
`along` runs up Siaka Stevens Street to the north-east, towards the Cotton Tree; `out` runs away from that street.
"""


def draw(h):
    k = 111320 * 0.98905
    s = h.site(42.7, h.pin[0] - 0.1 / 111320, h.pin[1] - 0.9 / k)
    part = h.part
    L, W = 15.8, 12.1
    p = [part(s.box(-0.2, L + 0.2, -0.2, W + 0.2), 0, 0.5),
         part(s.box(0, L, 0, W), 0.5, 3.8),
         part(s.box(-1.0, L + 1.0, -1.0, W + 1.0), 3.8, 7.0, 3.1, 'hipped'),
         part(s.box(4.3, L - 4.3, W / 2 - 1.5, W / 2 + 1.5), 5.7, 7.5, 1.3, 'gabled'),
         # The extension: two storeys, its hipped roof, and the lower block at its far end.
         part(s.box(-22.4, -2.0, 5.5, 17.6), 0, 6.5),
         part(s.box(-23.0, -1.4, 4.9, 18.2), 6.5, 9.3, 2.7, 'hipped'),
         part(s.box(-26.9, -22.4, 6.5, 16.4), 0, 4.6)]
    o = [s.box(0, L, 0, W),
         s.ring([(-22.4, 5.5), (-2.0, 5.5), (-2.0, 17.6), (-22.4, 17.6), (-22.4, 16.4), (-26.9, 16.4), (-26.9, 6.5), (-22.4, 6.5)])]
    # Its mark: the old building's end, the gablet on the wide roof.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '.####.####.']
    return {'o': o, 'p': p, 'v': 205, 'g': mark}
