"""Louvre-Lens, 99 rue Paul Bert, Lens (SANAA: Kazuyo Sejima and Ryue Nishizawa, with Imrey Culbert; opened 2012).

A chain of five single-storey boxes, 360 m from end to end, laid on the old pithead of colliery 9, each joined to the
next only at a corner and turned a little from it: from west to east La Scène (the auditorium), the temporary
exhibition gallery, the square glass entrance hall in the middle, the Galerie du Temps (120 m long, walls of polished
aluminium) and the Pavillon de verre. A sixth, smaller block of services stands off the hall's south-east corner,
against the west end of the Galerie du Temps: aluminium above, a glazed band below, as high as the rest.
All walls stop at one height. The roofs behind them look flat from the ground but are very low pitches: a hip on
La Scène and on the Pavillon de verre, a long gable on each gallery, six hipped bays side by side on the hall, with one
round rooflight. No volume stands above the others and La Scène has no fly tower.

Sources, plan: OpenStreetMap (ways 194620910 to 194620916, traced from the French cadastre of 2012, each volume named),
which IGN's aerial photograph and laser survey match edge for edge, so the outlines are used as they are.
Heights: SANAA's façade details (on Divisare) give the wall tops of the Galerie du Temps, the hall and the Pavillon de
verre as 6.05 m above ground. IGN's LiDAR HD surface and terrain models (read at 0.5 m) give the roofs above the ground
beside each volume: ridges at 6.5 m on La Scène, 6.3 on the temporary gallery, 6.6 on the hall (its rooflight 6.85),
6.4 on the Galerie du Temps and 7.05 on the Pavillon de verre; the service block's flat roof lies at 5.85 behind its rim.
Looks: photographs by Hufton + Crow, Julien Lanoo and others on Divisare, from the south-west garden (service block and
hall) and from the park to the north-east (hall and galleries), and IGN's aerial photograph.
Published lengths: 360 m in all (Mérimée ACR0001812), 120 m for the Galerie du Temps.

Estimated: the wall tops of La Scène, the temporary gallery and the service block are taken as the same 6.05 m, which the
laser survey allows within about 0.2 m. The ground, and the roofs with it, stand about 2 m higher at La Scène than at the
hall; the model stands every volume on level ground. Left out: the smoke hatches (about 0.3 m) and the grid of glazing
and sunshades that covers the gallery roofs, which lies in the roof's own plane; the separate administration building
160 m south-west and the round restaurant in the park, neither part of the chain.
The frame for the roofs is in metres at the pin: `along` runs east, `out` runs south. The pin lies inside the hall.
"""

HALL = [[2.803841, 50.431023], [2.803848, 50.43099], [2.803873, 50.430879], [2.803896, 50.430777], [2.803948, 50.430489],
        [2.804196, 50.430513], [2.804455, 50.430538], [2.804702, 50.430556], [2.804749, 50.430559], [2.804907, 50.430568],
        [2.804862, 50.430762], [2.804848, 50.430839], [2.804828, 50.430951], [2.804802, 50.431091], [2.804508, 50.431059],
        [2.804229, 50.431038], [2.803995, 50.431029], [2.803841, 50.431023]]
TEMPORARY = [[2.802762, 50.43116], [2.802753, 50.431022], [2.802979, 50.431013], [2.803279, 50.431009], [2.803523, 50.431012],
             [2.803841, 50.431023], [2.803995, 50.431029], [2.80399, 50.431068], [2.803969, 50.431242], [2.803715, 50.431233],
             [2.803313, 50.431227], [2.80277, 50.431235], [2.802762, 50.43116]]
GALERIE_DU_TEMPS = [[2.804799, 50.43032], [2.805274, 50.430346], [2.80553, 50.430363], [2.806059, 50.430405],
                    [2.806512, 50.430449], [2.806479, 50.430566], [2.806475, 50.430597], [2.806463, 50.430688],
                    [2.805861, 50.430632], [2.805304, 50.430591], [2.804907, 50.430568], [2.804749, 50.430559],
                    [2.80479, 50.430376], [2.804799, 50.43032]]
SERVICE = [[2.80479, 50.430376], [2.804452, 50.430344], [2.804454, 50.430338], [2.804468, 50.430286], [2.804477, 50.430254],
           [2.80449, 50.43021], [2.804495, 50.430191], [2.804569, 50.430199], [2.80482, 50.430226], [2.804799, 50.43032],
           [2.80479, 50.430376]]
PAVILLON_DE_VERRE = [[2.806475, 50.430597], [2.807155, 50.430607], [2.807147, 50.430818], [2.806467, 50.430809],
                     [2.806463, 50.430688], [2.806475, 50.430597]]
SCENE = [[2.80277, 50.431235], [2.802778, 50.431362], [2.802182, 50.431384], [2.802126, 50.431386], [2.802106, 50.431184],
         [2.802762, 50.43116], [2.80277, 50.431235]]


WALL = 6.05     # the top of every wall above the ground beside it


def draw(h):
    part = h.part
    s = h.site(90)

    def roof(nw, ne, se, sw, north=0.0, south=1.0, edge_n=2.0, edge_s=2.0, ends=2.0):
        """A four-cornered roof ring inside a volume's four corners: from `north` to `south` of its depth, drawn in from
        the walls by the metres given (the walls bow by up to 1.8 m, the ridges do not)."""
        nw, ne, se, sw = (s.of(p) for p in (nw, ne, se, sw))

        def on(a, b, t):
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        depth = ((sw[0] - nw[0]) ** 2 + (sw[1] - nw[1]) ** 2) ** 0.5
        length = ((ne[0] - nw[0]) ** 2 + (ne[1] - nw[1]) ** 2) ** 0.5
        t0, t1, e = north + edge_n / depth, south - edge_s / depth, ends / length
        w0, w1, e0, e1 = on(nw, sw, t0), on(nw, sw, t1), on(ne, se, t0), on(ne, se, t1)
        return s.ring([on(w0, e0, e), on(w0, e0, 1 - e), on(w1, e1, 1 - e), on(w1, e1, e)])

    outline = [SCENE, TEMPORARY, HALL, GALERIE_DU_TEMPS, PAVILLON_DE_VERRE, SERVICE]
    p = [part(ring, 0, WALL) for ring in outline]
    p += [
        part(roof(SCENE[3], SCENE[1], SCENE[5], SCENE[4], edge_n=1, edge_s=1, ends=1), WALL, 6.5, 0.45, 'hipped'),
        part(roof(TEMPORARY[11], TEMPORARY[8], TEMPORARY[6], TEMPORARY[1]), WALL, 6.3, 0.25, 'gabled'),
        part(roof(GALERIE_DU_TEMPS[11], GALERIE_DU_TEMPS[7], GALERIE_DU_TEMPS[4], GALERIE_DU_TEMPS[0]), WALL, 6.4, 0.35, 'gabled'),
        part(roof(PAVILLON_DE_VERRE[3], PAVILLON_DE_VERRE[2], PAVILLON_DE_VERRE[1], PAVILLON_DE_VERRE[0], edge_n=1.5, edge_s=1.5, ends=1.5),
             WALL, 7.05, 0.85, 'hipped'),
    ]
    # The hall's six bays, north to south, split where the laser survey shows the valleys.
    valleys = [0.0, 0.19, 0.345, 0.5, 0.65, 0.81, 1.0]
    for i in range(6):
        p.append(part(roof(HALL[0], HALL[13], HALL[9], HALL[4], valleys[i], valleys[i + 1], 2.0 if i == 0 else 0, 2.0 if i == 5 else 0),
                      WALL, 6.6, 0.4, 'hipped'))
    # The round rooflight, 8.6 m across.
    a, o = s.of([2.804383, 50.430751])
    p.append(part(s.circle(a, o, 4.3, 24), WALL, 6.85))
    # Its mark on the map: the plan, five boxes touching at their corners, stepping down from west to east.
    mark = ['##.........',
            '#####......',
            '...###.....',
            '...###...##',
            '....######.']
    # Seen from the park to the north, where visitors arrive: the camera looks a little east of south.
    return {'o': outline, 'p': p, 'v': 173, 'g': mark}
