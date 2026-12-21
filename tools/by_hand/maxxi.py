"""MAXXI, Museo nazionale delle arti del XXI secolo, Via Guido Reni 4a, Flaminio, Rome (Zaha Hadid, 1998-2010), with
the old block of the Caserma Montello that it keeps on Via Guido Reni.

Sources: OpenStreetMap's outline of the museum (way 180707908, building=museum, inside the MAXXI site relation 8748353),
which matches the Esri World Imagery aerial at zoom 19 closely; the aerial itself, traced for the parts; the
published maximum height, 22.90 m (e-architect's project data). No Commons photograph could be fetched (the Commons API
refused with a rate limit), so the heights below the top are estimated from the aerial's shadows and the storey
counts described in the sources: the long west arm along Via Masaccio about 13 m, the bands running down to Via Guido
Reni 12 to 18 m, the top gallery (Gallery 5) to the published 22.9 m with its cantilevered end raised over the piazza
on columns (underside estimated at 10.5 m). The barracks block: an L with a short north wing and a tiled hipped roof,
traced from the aerial; its height (eaves 13 m, ridge 16 m) is estimated.

`along` runs east-north-east (bearing 75) with Via Guido Reni; `out` runs square to it, south-south-east, towards the
street; the pin (on the museum's east edge, over Piazza Alighiero Boetti) is the origin. Via Masaccio side is at
out = -60, the Via Guido Reni front at out = 70.
"""


def draw(h):
    s = h.site(75)
    part = h.part
    R = s.ring
    p = []
    # The long west arm along Via Masaccio, a gallery with skylight fins, turning south at its east end.
    p.append(part(R([(-135.5, -54), (-125.5, -58), (-72.6, -60), (-50, -58.6), (-40, -55.6), (-33, -49),
                     (-38, -37), (-46, -40), (-57, -41.5), (-75, -42), (-135, -41)]), 0, 13.0))
    # The west band, from the bend of the arm straight down to Via Guido Reni.
    p.append(part(R([(-53.2, -28), (-40, -38), (-30, -30), (-33, -6), (-32, 18), (-38, 45), (-42, 70), (-56, 70),
                     (-56.3, 48.7), (-51.3, 48.5)]), 0, 14.0))
    # The inner, lower bands between it and the east band, roofed with skylight fins.
    p.append(part(R([(-34, -8), (-24, -12), (-17, -5), (-8, 12), (-4, 30), (-2, 45), (-32.5, 45.8), (-33, 18)]), 0, 11.5))
    # The east band, curving down the piazza side to the barracks.
    p.append(part(R([(-12, -22), (-8.8, -17.3), (-0.3, -0.3), (8.5, 12.5), (7, 20), (8.9, 32), (10.8, 45), (-2, 45),
                     (-4, 30), (-8, 12), (-17, -5), (-24, -12)]), 0, 18.0))
    # The glazed link at the east end of the barracks, at the entrance from the piazza.
    p.append(part(R([(-2, 45), (10.8, 45), (10.8, 57.8), (3.5, 57.3)]), 0, 8.0))
    # Gallery 5, the top: the body over the bands, and its end cantilevered over the piazza on columns.
    p.append(part(R([(-52, -22), (-38, -35), (-11, -36), (-7, -26.4), (-21.6, -20.7), (-35, -4.7), (-46, -6.6)]), 0, 22.9))
    p.append(part(R([(-38, -35), (-25, -48), (-15, -49), (-11, -36)]), 10.5, 22.9))
    # The barracks block kept from the Caserma Montello: an L along Via Guido Reni and a short north wing, hipped.
    p.append(part(R([(-41, 44.3), (-32.5, 45.8), (-33.9, 51.2), (3.5, 57.3), (4.2, 67.8), (-41, 64.9)]), 0, 16.0, 3.0, 'hipped'))
    p.append(part(R([(-17.5, 41.3), (-5.1, 44.2), (-7.3, 54.9), (-20.2, 53.3)]), 0, 16.0, 3.0, 'hipped'))
    # The ground the building covers, as OpenStreetMap outlines it (way 180707908), in along/out.
    outline = [(-125.5, -58.1), (-72.6, -60.0), (-68.6, -59.4), (-66.0, -58.5), (-63.8, -57.1), (-50.0, -58.6),
               (-44.9, -57.8), (-39.7, -55.6), (-35.6, -52.2), (-31.9, -48.6), (-25.0, -40.2), (-14.9, -48.1),
               (-6.6, -26.4), (-12.1, -22.0), (-8.8, -17.3), (-0.3, -0.3), (8.5, 12.5), (7.6, 16.1), (7.0, 20.1),
               (7.2, 24.3), (7.2, 28.4), (8.9, 32.1), (10.0, 36.3), (10.8, 57.8), (2.8, 57.9), (3.7, 68.3), (-56.0, 70.0),
               (-56.3, 54.4), (-56.4, 48.7), (-51.3, 48.5), (-53.2, -28.3), (-53.7, -31.9), (-55.1, -35.5),
               (-57.1, -38.5), (-59.8, -41.0), (-63.0, -43.1), (-66.0, -44.2), (-70.2, -44.4), (-135.1, -41.0),
               (-135.6, -53.8), (-125.5, -54.1)]
    # Its mark: the cantilevered top gallery on its columns over the lower bands, seen from the piazza.
    mark = ['...........',
            '.########..',
            '.#########.',
            '.#########.',
            '...#..#....',
            '#####.#####',
            '###########',
            '###########',
            '###########']
    # Seen from Piazza Alighiero Boetti, the camera looks west-north-west at the bands and the raised Gallery 5.
    return {'o': [R(outline)], 'p': p, 'v': 290, 'g': mark}
