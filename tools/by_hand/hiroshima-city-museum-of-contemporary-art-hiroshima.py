"""Hiroshima City Museum of Contemporary Art, Hijiyama Park 1-1, Minami-ku (Kisho Kurokawa, opened 3 May 1989; renovated
December 2020 to March 2023).

From an aerial photograph of the whole building on its hilltop (heroesofadventure.com listing), the 2023 photographs of
the approach plaza from the stairs and from inside the ring (Panasonic lighting case study; Cool Hunting), the Japanese
Wikipedia article (two storeys above ground and two below, over 60 % of the floor area buried; stone, tile and aluminium
from the ground up; gabled roofs after the kura storehouse) and OpenStreetMap's five outlines (ways 109034916, -917,
-921, -932, -938, all tagged with the museum's Wikidata item). The building runs along the ridge of Hijiyama: a round
approach plaza in the middle, a ring of two-storey glazed rooms under a canopy carried on stone columns, open to the sky
in the centre and split by a slit that points north-west to the hypocentre; on either side a wing of long gabled
aluminium roofs, two bars side by side; the longer south-west wing ends in a round-ended low block with a drum and a
barrel-roofed end, the north-east wing in a curved low wall.
Published: the storey count, the plan (OpenStreetMap, which matches the aerial view). Estimated from the photographs:
the canopy's underside about 8 m, its two halves rising to about 15.5 m at the slit and falling to about 11 m at the
back; the wings' eaves 8.5 m and ridges 12.5 m; the drum 14 m; the low end blocks 3.5 to 5 m. The ground is taken as
level at the plaza; the hill falls away round the building.
Frames: `n` / `e` are metres north / east of the pin, which sits in the open centre of the ring. In the wing frames
`along` runs up each wing's axis (bearing 40 for the north-east wing, 27 for the south-west one, negative along = south-
west) and negative `out` is the front, toward the city.
"""
import math


def draw(h):
    part = h.part
    c = h.site(0)                     # along = north, out = east
    ne = h.site(40)
    sw = h.site(27)
    p = []

    def en(pts):
        r = [c.at(n, e) for e, n in pts]
        return r + [r[0]]

    # The approach plaza: a ring of glazed rooms (outer part) under a canopy that spans out over the colonnade to the open
    # centre; the canopy is split at bearing 306 and its two halves rise toward the slit.
    ca, co = 0.3, 0.2                 # the ring's centre (north, east of the pin)
    slit, half = 306, 8
    segs = 14
    span = 360 - 2 * half
    for i in range(segs):
        d0 = slit + half + span * i / segs
        d1 = slit + half + span * (i + 1) / segs
        mid = (d0 + d1) / 2 - slit
        t = abs(((mid + 180) % 360) - 180) / 180          # 0 at the slit, 1 at the back
        top = round(15.5 - 4.5 * t, 1)
        p.append(part(c.arc(ca, co, 11.5, 15.9, d0, d1, 4), 0, 8.0))
        p.append(part(c.arc(ca, co, 7.7, 15.9, d0, d1, 4), 8.0, top))
    # The stone columns round the open centre.
    for i in range(10):
        d = math.radians(slit + 18 + i * 32.4)
        p.append(part(c.circle(ca + 8.6 * math.cos(d), co + 8.6 * math.sin(d), 0.6, 10), 0, 8.0))

    # North-east wing (permanent collection): two gabled bars side by side.
    p.append(part(ne.box(11, 55, -11.8, 0.6), 0, 12.5, 4.0, 'gabled'))
    p.append(part(ne.box(10, 52.5, 0.6, 14.3), 0, 12.5, 4.0, 'gabled'))
    # Its curved end wall (OpenStreetMap way 109034938), low.
    arc = [(26.3, 49.4), (31.3, 55.5), (34.4, 57.9), (38.1, 59.1), (42.4, 58.8), (46.1, 56.7), (48.3, 53.6), (49.4, 50.6),
           (48.8, 46.9), (47.8, 43.5), (42.8, 36.4), (42.0, 37.1), (46.4, 43.7), (47.8, 46.9), (48.3, 50.1), (47.6, 53.1),
           (45.4, 55.8), (42.3, 58.0), (38.1, 58.1), (34.7, 57.2), (31.8, 54.8), (27.0, 48.9)]
    p.append(part(en(arc), 0, 3.0))

    # South-west wing (special exhibitions): a long front bar and a rear bar, both gabled, with a lower block in front.
    p.append(part(sw.box(-70, -14, -16, -4), 0, 12.5, 4.0, 'gabled'))
    p.append(part(sw.box(-56, -13, -4, 8.3), 0, 12.5, 4.0, 'gabled'))
    p.append(part(sw.box(-56, -30, -23.7, -16), 0, 5.0))
    # Its round-ended low block at the far end (way 109034917), the barrel end of the front bar and the drum behind it.
    end = [(-27.2, -48.8), (-33.9, -62.8), (-27.8, -65.7), (-31.5, -73.2), (-36.3, -77.7), (-42.0, -80.5), (-48.1, -81.0),
           (-55.0, -79.9), (-60.1, -74.8), (-63.0, -69.6), (-64.0, -63.6), (-63.2, -57.1), (-59.8, -50.2), (-52.9, -53.8),
           (-46.0, -39.2)]
    p.append(part(en(end), 0, 3.5))
    p.append(part(sw.box(-77, -70, -15, -5), 0, 9.5, 5.0, 'round'))
    p.append(part(sw.circle(-60, 3.5, 4.5, 24), 0, 14.0, 4.5, 'dome'))

    # The ground the building covers: OpenStreetMap's outlines (metres east, north of the pin).
    ring = [(-5.0, 5.7), (-11.2, 11.5), (-9.5, 12.8), (-7.3, 14.4), (-1.8, 16.2), (4.0, 15.9), (8.8, 13.8), (13.5, 9.2),
            (15.8, 3.8), (15.7, -3.5), (13.0, -9.1), (8.7, -13.1), (3.3, -15.3), (1.3, -15.4), (-1.8, -15.5), (-7.4, -13.7),
            (-12.3, -9.5), (-15.6, -2.1), (-15.1, 4.8), (-14.1, 7.4), (-11.2, 5.8), (-6.6, 3.4), (-7.3, 1.1), (-7.2, -1.3),
            (-6.4, -3.5), (-5.0, -5.3), (-3.0, -6.7), (-0.8, -7.4), (1.8, -7.3), (4.2, -6.5), (6.0, -5.0), (7.2, -3.2),
            (8.0, -0.6), (7.8, 2.0), (7.0, 4.0), (5.6, 5.7), (4.0, 6.9), (2.2, 7.6), (0.2, 7.8), (-1.8, 7.5), (-3.5, 6.8)]
    wing_ne = [(-1.8, 16.2), (26.3, 49.4), (27.0, 48.9), (42.0, 37.1), (42.8, 36.4), (41.1, 34.0), (44.7, 31.0),
               (15.7, -3.5), (15.8, 3.8), (13.5, 9.2), (8.8, 13.8), (4.0, 15.9)]
    wing_sw = [(1.3, -15.4), (-18.0, -53.5), (-27.2, -48.8), (-46.0, -39.2), (-34.8, -16.2), (-26.1, -20.6), (-18.8, -6.5),
               (-15.6, -2.1), (-12.3, -9.5), (-7.4, -13.7), (-1.8, -15.5)]
    o = [en(ring), en(wing_ne), en(wing_sw), en(end), en(arc)]

    # Its mark: the view up the stairs, the two halves of the canopy split by the slit between the gabled wings.
    mark = ['...........',
            '...##.##...',
            '..###.###..',
            '#.###.###.#',
            '###########',
            '##.#...#.##',
            '##.#...#.##',
            '##.#...#.##',
            '###########']
    # Seen from the city side up the stairs, looking south-east through the slit.
    return {'o': o, 'p': p, 'v': 126, 'g': mark}
