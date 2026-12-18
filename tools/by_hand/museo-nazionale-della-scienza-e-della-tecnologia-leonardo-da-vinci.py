"""Museo Nazionale della Scienza e della Tecnologia Leonardo da Vinci, Via San Vittore 21, Milan.

The museum is the Olivetan monastery of San Vittore al Corpo (first cloister 1508 to 1524, second 1553 to 1559),
burnt out by incendiary bombs in 1943 and rebuilt as a museum from 1947 (Piero Portaluppi with Ferdinando Reggiori and
others; the office wing on Via San Vittore new-built on a concrete frame behind its 18th-century front, 1952 to 1954),
with two later halls in the yard to the south-east: the Railway Pavilion (a steel frame given by the Milan Fair, 1953)
and the Air and Sea Pavilion (Egizio Nichelli, 1960 to 1964).

OpenStreetMap has no building tagged as the museum: the monastery is an untagged-name multipolygon (relation 164302,
three levels) with its two great cloisters and two small courts as holes, and the two pavilions are separate ways with
no heights. That outline matches the Esri aerial view well and is kept here as the ground the monastery covers.
Sources: the regional heritage record (Lombardia Beni Culturali, SIRBeC MI060-00011 and MI060-00010: semi-basement,
raised ground floor and two floors in the monastery, under two-pitched tiled roofs; five floors above ground in the
office wing; one floor in the Railway Pavilion; ground and first floor in the Air and Sea Pavilion under a vaulted,
hipped roof); photographs on Wikimedia Commons (the entrance front on the square, "Facciata ingresso San Vittore Museo
scienza e tecnologia Milano.jpg"; the square from Via San Vittore, "Milano, Borgo San Vittore 01.jpg"; a cloister with
the church behind, "Milano - Museo nazionale della scienza e della tecnologia Leonardo da Vinci.jpg") and the aerial
view. No heights are published: all of them are estimated from the photographs by counting storeys (about 4 m each, the
vaulted monastery floors higher): the cloister ranges to the eaves at 12 to 14 m with ridges to 15 to 18 m; the corner
block and office wing on Via San Vittore to 19 m; the pedimented entrance block on the square to 18 m with its gable to
21.5 m; the Railway Pavilion 10 m with a low roof to 13 m; the Air and Sea Pavilion 14 m with a roof to 17.5 m. The
submarine Enrico Toti (S 506), which lies beside the Railway Pavilion, is added at its mapped outline.

`along` runs north-east, with the cloister ranges, from the south-west wing towards Via San Vittore; `out` runs
south-east, from the church side (out = -73) to the yard (out = -12) and on over the pavilions. The pin lies in the
yard, 12 m south-east of the monastery and 3 m from the Railway Pavilion.
"""

MONASTERY = [[9.1716162, 45.4628696], [9.1712442, 45.4629835], [9.1708792, 45.4630946], [9.1707985, 45.4630198],
             [9.1707756, 45.4629998], [9.1706488, 45.4628892], [9.1704462, 45.4627138], [9.1699711, 45.4622763],
             [9.1699163, 45.4623035], [9.1698731, 45.4623272], [9.1698683, 45.4623217], [9.1698086, 45.462274],
             [9.169785, 45.4622885], [9.1696867, 45.4622035], [9.1696751, 45.4622136], [9.1695934, 45.4621527],
             [9.1696238, 45.4621345], [9.1695928, 45.462108], [9.1695607, 45.4621216], [9.1695469, 45.4621099],
             [9.169458, 45.4620263], [9.169445, 45.462016], [9.1695315, 45.461966], [9.1693412, 45.4618026],
             [9.1695697, 45.461678], [9.1696862, 45.4616118], [9.1699991, 45.4614341], [9.1700734, 45.4615005],
             [9.1697603, 45.46167], [9.169986, 45.4618593], [9.1702948, 45.4616914], [9.1704272, 45.4618073],
             [9.170938, 45.4622645], [9.1709509, 45.462276], [9.1712195, 45.4625164], [9.1716162, 45.4628696]]
COURTS = [
    [[9.1706433, 45.4627901], [9.1703529, 45.4625328], [9.1707127, 45.4623331], [9.1710031, 45.4625904],
     [9.1707973, 45.4627046], [9.1706433, 45.4627901]],
    [[9.1702059, 45.4624015], [9.1700117, 45.4622262], [9.1699989, 45.4622146], [9.1699321, 45.4621543],
     [9.1702947, 45.4619569], [9.1705684, 45.4622041], [9.1704611, 45.4622626], [9.1704442, 45.4622718],
     [9.1702059, 45.4624015]],
    [[9.1709785, 45.4629508], [9.1708838, 45.4628673], [9.1711702, 45.4627074], [9.1713213, 45.4628399],
     [9.1712132, 45.4629023], [9.1711545, 45.4628512], [9.1709785, 45.4629508]],
    [[9.1696573, 45.461727], [9.1694559, 45.4618393], [9.1696361, 45.462], [9.1696983, 45.4619688],
     [9.1697366, 45.4620037], [9.1698803, 45.4619246], [9.1696573, 45.461727]],
]
RAILWAY = [[9.1714174, 45.4614406], [9.1712892, 45.4613285], [9.1711604, 45.4612159], [9.170455, 45.4616129],
           [9.1705779, 45.461723], [9.1707119, 45.4618375], [9.1714174, 45.4614406]]
AIR_SEA = [[9.1710525, 45.4608987], [9.1716187, 45.4605796], [9.1720713, 45.4609879], [9.1714921, 45.4613095],
           [9.1714513, 45.4612714], [9.1711025, 45.4609454], [9.1710755, 45.4609596], [9.1710259, 45.4609161],
           [9.1710656, 45.4609109], [9.1710525, 45.4608987]]
TOTI = [[9.1709515, 45.4618017], [9.1708992, 45.4618207], [9.1708825, 45.4618137], [9.1708765, 45.4618013],
        [9.1709141, 45.4617688], [9.1710223, 45.4617123], [9.1711622, 45.4616364], [9.1713438, 45.4615611],
        [9.1713525, 45.4615696], [9.1712276, 45.461653], [9.1712019, 45.461672], [9.1710586, 45.4617464],
        [9.1709515, 45.4618017]]


def draw(h):
    s = h.site(38.3, 45.46178, 9.17059)
    part = h.part
    p = []
    # The whole monastery, courts open, to the lowest eaves: it fills the odd corners between the ranges.
    p.append([[MONASTERY] + COURTS, 0, 12.0, 0, '', None, 0])

    def rng(pts, eave, ridge, shape='gabled', across=0):
        """A range of the monastery: walls to the eaves, then its roof."""
        ring = s.ring(pts)
        p.append(part(ring, 0, eave))
        q = part(ring, eave, ridge, ridge - eave, shape)
        q[6] = across
        p.append(q)

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    # The office wing on Via San Vittore, five floors behind the old front, following the skewed street line, and the
    # corner block on the square with the two arches.
    rng([(132.8, -12.3), (144.8, -12.3), (128.8, -73.0), (116.8, -73.0)], 19.0, 22.0, 'hipped')
    rng([(107.0, -73.0), (116.8, -73.0), (121.0, -57.0), (107.0, -57.0)], 19.0, 22.0, 'hipped')
    # The pedimented entrance block on the square, its gable facing the square.
    rng(box(93.0, 107.0, -73.0, -55.0), 18.0, 21.5, 'gabled')
    # The range across the north-east end of the first cloister, and the yard side of the small court.
    rng(box(90.8, 109.0, -55.0, -12.3), 14.0, 17.5, 'gabled')
    rng([(109.0, -28.3), (128.5, -28.3), (132.8, -12.3), (109.0, -12.3)], 14.0, 17.0, 'gabled')
    # The low two-storey range on the square between the entrance and the church, and on along the church.
    rng(box(54.3, 93.0, -73.0, -66.5), 12.0, 14.5, 'skillion')
    rng(box(1.0, 54.3, -73.0, -66.3), 12.0, 14.5, 'skillion')
    # The long double range on the yard side of both cloisters, and the middle range between them.
    rng(box(-22.0, 90.8, -30.6, -12.2), 14.0, 18.5, 'gabled')
    rng(box(36.0, 54.3, -66.5, -30.6), 14.0, 18.0, 'gabled')
    # The south-west end: the range closing the second cloister, and the wing round the small court.
    rng(box(-22.0, 1.0, -84.0, -30.6), 13.0, 17.0, 'gabled')
    rng(box(-58.6, -49.6, -78.0, -12.3), 12.0, 15.0, 'gabled')
    rng(box(-49.7, -22.0, -86.0, -73.6), 12.0, 15.0, 'gabled')
    rng(box(-49.7, -22.0, -53.5, -43.0), 12.0, 15.0, 'gabled')
    # The Railway Pavilion: one tall hall on a cast-iron frame, its roof running the length of the hall.
    p.append(part(RAILWAY, 0, 10.0))
    p.append(part(RAILWAY, 10.0, 13.0, 3.0, 'gabled'))
    # The Air and Sea Pavilion: two floors above ground under a low vaulted roof.
    p.append(part(AIR_SEA, 0, 14.0))
    p.append(part(AIR_SEA, 14.0, 17.5, 3.5, 'hipped'))
    # The submarine Enrico Toti on its cradle, and its sail.
    p.append(part(TOTI, 1.0, 6.5, 2.5, 'round'))
    a, o = s.of([9.1711, 45.46168])
    p.append(part(s.box(a - 3.0, a + 3.0, o - 1.0, o + 1.0), 6.0, 10.5))
    outline = [MONASTERY] + COURTS
    # Its mark: the entrance front on the square, the corner block with its two arches, the pedimented entrance block,
    # and the lower wing running on towards the church.
    mark = ['.......#...',
            '......###..',
            '#####.###..',
            '#.#.#.#.###',
            '#####.#####',
            '#.#.#.#.#.#',
            '###########',
            '#..#..#.#.#',
            '#..#..#####']
    # Seen from Via San Vittore at the corner of the square, looking south-south-east at the entrance front.
    return {'o': outline + [RAILWAY, AIR_SEA], 'p': p, 'v': 165, 'g': mark}
