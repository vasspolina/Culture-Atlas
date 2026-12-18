"""BMW Museum, Munich: the "bowl" (Karl Schwanzer, 1973) and the low building joined to it (Atelier Brueckner, 2004 to 2008).

Sources: the photograph from the west with the BMW tower behind (Wikimedia Commons, "Musee BMW 004.jpg"), the aerial
view of the bowl from the south-west with the roof logo and the glazed entrance drum ("Museo BMW, Munich, Alemania
2012-04-28, DD 01.JPG"), the Wikipedia and Structurae figures and OpenStreetMap (way 298266716, "BMW Museum", and its
parts). Published: the bowl is about 20 m across at its foot and about 40 m across at its flat roof; OpenStreetMap's
circle is 40.8 m, kept here. OpenStreetMap gives the roof in two halves, the west one at 21 m and the east one at 19 m,
and the photograph shows that step across the middle of the roof, with the blue band running down the side where it
meets the rim; both heights are kept. Estimated from the photographs: the glazed drum under the bowl (about 23 m
across, 4.5 m high), the thin ring it carries, and the bowl's curve, which swells from about 24 m across where it
leaves the drum to its widest, 40.8 m, at about 13 to 15 m, then draws in a little to the rim. The low building to
the north is OpenStreetMap's part at 6 m. `along` runs north from the middle of the bowl, `out` runs east.
"""
import math


def draw(h):
    s = h.site(0, 48.1765925, 11.5591075)
    part = h.part
    p = []

    def disc(r, n=36):
        return s.circle(0, 0, r, n)

    def half(r, west, n=18):
        # half a disc either side of the north-south line through the middle (out < 0 is west)
        t0 = 180 if west else 0
        pts = [(r * math.cos(math.radians(t0 + 180 * i / n)), r * math.sin(math.radians(t0 + 180 * i / n))) for i in range(n + 1)]
        return s.ring(pts)

    # The glazed drum at the foot, set back under the bowl, and the thin ring on its columns.
    p.append(part(disc(11.5), 0, 4.0))
    p.append(part(disc(12.6), 4.0, 4.8))
    # The bowl's underside: slices swelling from 24 m across to the full 40.8 m at 13 m.
    z0, z1, r0, r1 = 4.8, 13.0, 12.0, 20.4
    n = 9
    for i in range(n):
        za, zb = z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n
        c = 1 - (zb - z0) / (z1 - z0)
        r = r0 + (r1 - r0) * math.sqrt(1 - c * c)
        p.append(part(disc(r), round(za, 2), round(zb, 2)))
    # The widest band, then the upper wall drawing in slightly to the rim.
    p.append(part(disc(20.4), 13.0, 15.5))
    p.append(part(disc(20.2), 15.5, 17.5))
    # The rim in two halves: the roof steps across the middle, west half higher.
    p.append(part(half(20.0, True), 17.5, 21.0))
    p.append(part(half(20.0, False), 17.5, 19.0))
    # The low building to the north, joined to the bowl (OpenStreetMap's part, 2 storeys, 6 m).
    low = [[11.558933, 48.176735], [11.559351, 48.176724], [11.559369, 48.177082], [11.558789, 48.177096], [11.55877, 48.176738],
           [11.558933, 48.176735]]
    p.append(part(low, 0, 6.0))
    # The ground it covers: OpenStreetMap's outline of the museum, the bowl and the low building.
    o = [[11.558789, 48.177096], [11.55877, 48.176738], [11.558933, 48.176735], [11.558877, 48.176692], [11.558855, 48.176665],
         [11.55884, 48.176636], [11.558833, 48.176599], [11.558836, 48.176565], [11.558847, 48.176534], [11.558863, 48.176508],
         [11.558914, 48.176462], [11.558944, 48.176445], [11.558997, 48.176424], [11.559063, 48.176412], [11.559101, 48.176409],
         [11.559143, 48.176411], [11.559187, 48.176417], [11.559235, 48.17643], [11.559295, 48.176458], [11.559338, 48.176491],
         [11.559355, 48.176511], [11.559374, 48.176545], [11.559382, 48.176576], [11.559382, 48.176611], [11.559361, 48.176666],
         [11.559323, 48.176707], [11.559298, 48.176726], [11.559351, 48.176724], [11.559369, 48.177082], [11.558789, 48.177096]]
    # Its mark: the bowl in profile, flat rim, swelling sides, on its small glazed drum.
    mark = ['.#########.',
            '###########',
            '###########',
            '###########',
            '.#########.',
            '..#######..',
            '....###....',
            '....###....']
    # Seen from the south-west, as from the Olympic Park: the glazed entrance under the bowl faces the viewer.
    return {'o': [o], 'p': p, 'v': 45, 'g': mark}
