"""EKKM, Contemporary Art Museum of Estonia, Kursi 5 (also given as Pohja puiestee 35), Kalamaja, Tallinn.

An auxiliary building of the Tallinn thermal power plant, put up in the 1950s (architect and exact date unknown, says
EKKM's own history), used by the plant until 1979, then empty until artists moved in and declared it a museum in 2006.
EKKM describes it as a three-storey industrial building. It stands as one long narrow range running north and south
beside the Kultuurikatel boiler house and its chimney, entered from Kursi street on its west side.

What stands where, from south to north: a two-storey block at the south end, its blank brick front painted yellow,
with a lower two-storey annex on its east side (striped walls, pitched eaves); behind it the tallest part, a
three-storey block, a little wider than the yellow one, painted pale blue, its flat roof carrying the pink "holy" neon
letters and a flagpole; then a two-storey middle range with the entrance; and at the north end a low single-storey
part among trees.

Sources: the four Commons photographs "EKKM 2023 001" to "004" (from the south-east, the south, the west across Kursi
street, and from high up on the south looking north over the roofs); the Estonian Land Board orthophoto (EESTIFOTO)
and its normalised surface model (nDSM, 1 m cells, ground at 0, surveyed 2020 to 2023), both read from the Land Board
WMS; OpenStreetMap way 26904802 (named EKKM, tourism=museum), whose outline the orthophoto and the surface model
confirm for the main range. Its east wing about 30 to 37 m from the south end (10 m by 7 m) shows as bare ground in
both, so it is left out. Published: three storeys, 1950s. Measured from the surface model (good to about a metre):
the yellow block 10 m high, the blue block 14 to 15 m, the middle range 9 to 10 m, the north part 4 to 5 m, the east
annex 6 to 8 m; the lengths and widths of each part from where those heights change, checked on the orthophoto.
Estimated: the annex's exact width and the flat tops (the surface model shows no pitch over any part).

The record's pin (59.4449, 24.7505) is about 48 m west-south-west of the building, on the open ground by Kursi 3.

`along` runs north (grid north of the Estonian L-EST97 frame, 0.64 degrees east of true north), from the south-west
corner of the yellow block; `out` runs east.
"""


def draw(h):
    # The south-west corner of the yellow block (L-EST97 542616, 6589913).
    s = h.site(0.64, 59.444884, 24.7511762)
    part = h.part
    p = []
    # The yellow block at the south end, two tall storeys under a flat roof.
    p.append(part(s.box(0, 10.5, 0, 7), 0, 10))
    # The lower striped annex on its east side.
    p.append(part(s.ring([(0.3, 7), (10.5, 7), (10.5, 9.2), (0.3, 8.6)]), 0, 7))
    # The blue three-storey block, the tallest part, a little wider than the yellow one.
    p.append(part(s.box(10.5, 22.5, 0, 10.5), 0, 14.5))
    # The two-storey middle range with the entrance on Kursi street.
    p.append(part(s.box(22.5, 40, 1, 7.5), 0, 9.5))
    # The low single-storey part at the north end.
    p.append(part(s.box(40, 51.5, 0.3, 6), 0, 4.5))
    ring = s.ring([(0, 0), (10.5, 0), (22.5, 0), (22.5, 1), (40, 1), (40, 0.3), (51.5, 0.3), (51.5, 6), (40, 6),
                   (40, 7.5), (22.5, 7.5), (22.5, 10.5), (10.5, 10.5), (10.5, 9.2), (0.3, 8.6), (0.3, 7), (0, 7)])
    # Its mark: from the south, the tall blue block behind the yellow front, the low annex at its right.
    mark = ['...........',
            '###########',
            '#.........#',
            '#.........#',
            '#######...#',
            '#.....#...#',
            '#.....#####',
            '#.....#..##',
            '#.....#..##',
            '#.....#..##',
            '###########']
    # Looking north-north-east from the Kultuurikatel side at the yellow front and the blue block, and along the
    # west front on Kursi street.
    return {'o': [ring], 'p': p, 'v': 25, 'g': mark}
