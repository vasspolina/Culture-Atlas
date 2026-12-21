"""Tehran Museum of Contemporary Art, North Kargar Street, Laleh Park (Kamran Diba with Nader Ardalan, opened 1977).

From OpenStreetMap's footprint of the main building (way 601652789, 'ساختمان اصلی موزه هنرهای معاصر'), which fits the
building on Esri's aerial photograph closely, the aerial photograph itself, and Wikimedia Commons photographs: the
west entrance on Kargar Street ("Tehran Museum of Contemporary Art.jpg", "... 1.JPG", "... (1).jpg"), the sunken
entrance court looking north ("Honar-e-Mo'aser Museum of Tehran.jpg"), the north side ("... NorthFacade.jpg") and the
skylight towers from the garden ("Contemporary arts tehran2.jpg"). Wikipedia says most of the museum lies below
ground, round a ramp that spirals down; it gives no dimensions. Every height here is estimated from the photographs
(the entrance doors at about 4.5 m): the walls about 4 to 6.5 m above the garden, the gallery skylights, quarter
cylinders on stone walls, to about 7.5 m, the four quarter-round towers round the central lantern to about 10.5 m and
the lantern itself to about 13 m. Plan positions come from the footprint and the aerial view: three long skylit
galleries run out to the north-west, one runs along the north-east side, a flat-roofed block lies to the south and
the entrance box faces west to the street. The sunken courts between them are drawn as roof at the walls' height.
`along` runs north-east (bearing 39, with the building's walls), `out` runs south-east; the pin is near the middle.
"""

RING = [
        [51.390186,35.710969],[51.390315,35.710978],[51.390165,35.710825],[51.390321,35.710715],[51.39044,35.710825],
        [51.390537,35.710766],[51.390606,35.710838],[51.390579,35.710859],[51.390761,35.71104],[51.39076,35.711061],
        [51.390721,35.711089],[51.390771,35.711135],[51.390823,35.711104],[51.390864,35.711146],[51.390863,35.711185],
        [51.390782,35.711235],[51.390793,35.711245],[51.390813,35.711244],[51.390826,35.71125],[51.39083,35.711263],
        [51.390824,35.711275],[51.390853,35.711301],[51.390816,35.711323],[51.390814,35.711336],[51.390806,35.711344],
        [51.390791,35.711346],[51.390784,35.711343],[51.390755,35.711363],[51.390785,35.711399],[51.390729,35.711439],
        [51.390738,35.71145],[51.390749,35.711449],[51.390759,35.711452],[51.390763,35.71146],[51.390763,35.711472],
        [51.390792,35.711502],[51.390632,35.711607],[51.390607,35.711578],[51.390568,35.711601],[51.390595,35.71163],
        [51.390541,35.711667],[51.390544,35.711675],[51.390542,35.711684],[51.390531,35.711692],[51.390521,35.711691],
        [51.390511,35.711688],[51.390479,35.711708],[51.390483,35.711719],[51.390478,35.711727],[51.39047,35.711732],
        [51.390461,35.711733],[51.39045,35.71173],[51.390416,35.711751],[51.390389,35.711724],[51.390375,35.711724],
        [51.390364,35.711719],[51.390357,35.711712],[51.390357,35.711703],[51.390359,35.711694],[51.390337,35.711674],
        [51.390325,35.711675],[51.390314,35.711673],[51.390307,35.711666],[51.390307,35.711656],[51.390309,35.711647],
        [51.390284,35.711618],[51.390318,35.711596],[51.390301,35.711582],[51.390145,35.711677],[51.390121,35.711651],
        [51.390109,35.711653],[51.390096,35.711652],[51.390086,35.711647],[51.390081,35.711638],[51.390086,35.711629],
        [51.390058,35.711602],[51.390218,35.711499],[51.390199,35.71148],[51.390168,35.711499],[51.390139,35.711469],
        [51.390132,35.71147],[51.390124,35.71147],[51.390117,35.711468],[51.390111,35.711464],[51.390107,35.711458],
        [51.390108,35.711452],[51.390113,35.711445],[51.390087,35.71142],[51.390241,35.711315],[51.390223,35.711299],
        [51.390194,35.711319],[51.390165,35.711291],[51.390158,35.711291],[51.390148,35.71129],[51.39014,35.711286],
        [51.390134,35.711279],[51.390133,35.711271],[51.390137,35.711262],[51.390111,35.711238],[51.390332,35.711093],
        [51.39031,35.711072],[51.390175,35.711062],[51.390175,35.711029]]


def draw(h):
    s = h.site(39)
    part = h.part
    o = [list(p) for p in RING] + [list(RING[0])]
    p = []

    def quarter(a0, a1, o0, o1, z0, rise, wall, n=4):
        """A gallery skylight: a quarter cylinder on a wall, its straight side on `wall` ('a0', 'a1', 'o0' or 'o1')."""
        for i in range(n):
            f = (1 - ((i + 0.5) / n) ** 2) ** 0.5
            b = [a0, a1, o0, o1]
            if wall == 'a1':
                b[0] = a1 - (a1 - a0) * f
            elif wall == 'a0':
                b[1] = a0 + (a1 - a0) * f
            elif wall == 'o1':
                b[2] = o1 - (o1 - o0) * f
            else:
                b[3] = o0 + (o1 - o0) * f
            p.append(part(s.box(*b), round(z0 + rise * i / n, 2), round(z0 + rise * (i + 1) / n, 2)))

    # The whole footprint at the height of its stone and concrete walls over the sunken galleries and courts.
    p.append(part(o, 0, 4.0))
    # The three galleries that run out north-west, each a long skylight, its curve to the south-west.
    for a0, a1, o0, o1 in ((-9.0, 2.4, -35.0, -9.0), (-23.0, -11.8, -20.5, 6.0), (-37.4, -26.0, -6.0, 18.0)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 4.0))
        quarter(a0, a1, o0, o1, 4.0, 3.6, 'a1')
    # The gallery along the north-east side, and the north block at its end.
    quarter(14.0, 24.0, -20.5, 4.0, 4.0, 3.6, 'a1')
    p.append(part(s.box(3.0, 14.0, -20.8, -11.0), 4.0, 6.0))
    # The south-east galleries, stepping in with the footprint.
    quarter(10.0, 22.0, 6.0, 23.0, 4.0, 3.0, 'o1')
    quarter(0.5, 10.0, 28.0, 41.0, 4.0, 3.0, 'o1')
    # The flat-roofed block to the south, and the entrance box that faces Kargar Street.
    p.append(part(s.ring([(-70.5, 26.5), (-70.5, 45.2), (-54.3, 45.8), (-54.2, 56.5), (-18.0, 53.3), (-18.0, 40.0),
                          (-48.0, 26.3)]), 4.0, 5.5))
    pav = [list(RING[i]) for i in (0, 1, 100, 101, 102)]
    p.append(part([*pav, pav[0]], 0, 6.5))
    # Small skylight towers over the inner galleries.
    for a, oo in ((-3.0, 2.0), (6.0, -4.0), (-14.0, 12.0), (2.0, 12.0)):
        p.append(part(s.box(a - 2.0, a + 2.0, oo - 2.0, oo + 2.0), 4.0, 7.0))
    # The central lantern, square and glazed, with a quarter-round tower on each side, curves turned outward.
    ca, co = -28.0, 31.0
    p.append(part(s.box(ca - 2.5, ca + 2.5, co - 2.5, co + 2.5), 4.0, 13.0))
    for da, do, wall in ((-5.0, 0, 'a1'), (5.0, 0, 'a0'), (0, -5.0, 'o1'), (0, 5.0, 'o0')):
        a, oo = ca + da, co + do
        p.append(part(s.box(a - 2.5, a + 2.5, oo - 2.5, oo + 2.5), 4.0, 7.0))
        quarter(a - 2.5, a + 2.5, oo - 2.5, oo + 2.5, 7.0, 3.5, wall, 3)
    # Its mark on the map: the entrance seen from the street, the lantern between its two quarter-round towers.
    mark = ['....###....',
            '..#.###.#..',
            '.##.###.##.',
            '###.###.###',
            '###.###.###',
            '###########',
            '###########',
            '###.....###',
            '###.....###']
    # From Kargar Street, as in the entrance photographs: the camera looks east at the entrance and the lantern.
    return {'o': [o], 'p': p, 'v': 74, 'g': mark}
