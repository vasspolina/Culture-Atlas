"""Chateau de Chantilly (Musee Conde), Chantilly (Petit Chateau, Jean Bullant, c. 1551-1560; Grand Chateau rebuilt by
Honore Daumet after Felix Duban's plans, 1876 to 1882, for the duc d'Aumale).

OpenStreetMap maps the chateau well (relation 17932896, outline multipolygon 2658413 with the Cour d'honneur as its
hole, and 23 building parts with heights), but the file the building view took from it held only one of those parts,
a 24.5 m block beside the pin. Here the whole mapped outline and its parts are kept, in metres, and corrected where the
photographs disagree: an aerial view from the south-east across the Terrasse du Connetable (Wikimedia Commons, "Aerial
image of Chateau de Chantilly (view from the southeast)") and a view from the entrance road ("Chateau de Chantilly
FRA 003"). The Grand Chateau is a triangle on its island: the entrance front, a low two-storey arcaded gallery with the
domed gate pavilion in its middle, runs between the chapel with its spire and corner tower at the south and the big
round Tour de la Minerve at the north-east; the Logis wing with its dormers runs north-west from the Minerve; the long
west wing under a steep slate roof closes the court, with the domed Tribune and the glazed Galerie de Peinture at the
back. The Petit Chateau, two storeys under tall roofs, lies to the south-west round the Cour de la Capitainerie.

All heights are OpenStreetMap's (estimates there; none are published) except: the chapel, cut to walls of 24 m, a 9 m
roof and a slender fleche to 45 m, estimated from the proportions in the entrance-road photograph; the gate pavilion,
lowered to 23 m under a dome as the aerial shows (mapped 26 m, pyramidal); four pieces the mapping leaves empty inside
the outline (the gallery from the west wing to the chapel, 20 m; the range between the court, the Tribune and the
Galerie de Peinture, 19 m; the court-side gallery of the Logis, 13 m; the single-storey arcade along the Petit
Chateau's court, 6 m); and the two round bastions at the entrance bridge, 9 m. Plan positions are all from the mapping,
which matches the aerial view.

`along` runs north-north-east (bearing 21) along the entrance front, from the chapel tower (along -26) to the Tour de la
Minerve (along 54); `out` runs east-south-east, out to the Terrasse du Connetable: the entrance front stands at out 37
to 42, the Petit Chateau at along -56 to 10, out -28 to 31. The origin is the record's pin, in the Petit Chateau.
"""

OUTER = [(20.3, 45.1), (21.1, 46), (22.2, 46.4), (23.2, 46.6), (24.5, 46.6), (25.7, 45.9), (27.2, 44.4), (27.8, 41.9),
         (40.4, 42.3), (49.2, 42.2), (49.3, 43.1), (49.7, 44), (50.4, 45), (51.4, 45.8), (52.6, 46.3), (53.6, 46.4),
         (54.7, 46.3), (55.6, 46), (56.4, 45.4), (57, 44.8), (57.5, 44.2), (57.8, 43.4), (58, 42.6), (57.9, 41.3),
         (57.5, 40), (56.9, 39.2), (56.1, 38.5), (55.4, 38), (54.6, 37.8), (55, 8.3), (55.9, 8.2), (56.7, 7.9),
         (57.7, 7.3), (58.5, 6.4), (59.1, 5.1), (59.2, 4.1), (59.1, 3.2), (58.8, 2.2), (58.3, 1.3), (57.6, 0.6),
         (56.8, 0.1), (55.5, -0.3), (48, -27.6), (48.2, -27.9), (48.2, -28.1), (48.1, -28.6), (47.9, -28.8),
         (47.9, -29.1), (48.9, -29.8), (49.4, -30.3), (49.9, -31.2), (50.2, -32.2), (50.3, -33), (50.2, -33.8),
         (49.9, -34.8), (49.2, -35.8), (48.4, -36.6), (47.4, -37.1), (46.5, -37.3), (45.7, -37.4), (44.9, -37.3),
         (44, -36.9), (43.1, -36.4), (42.3, -35.6), (41.8, -34.5), (41.5, -33.6), (41.5, -32.6), (41.7, -31.6),
         (42.2, -30.6), (42.7, -30), (43.3, -29.5), (43.4, -28.5), (36.3, -24.4), (28.6, -19.9), (25.5, -22.2),
         (11.5, -4), (11, -4.4), (10.8, -4.3), (10.5, -4.5), (10.1, -4.6), (9.7, -4.6), (9.3, -4.6), (8.9, -4.4),
         (8.5, -4.1), (8.3, -4.2), (7.9, -3.7), (-12.7, -22.2), (-19.3, -28.1), (-19.9, -28.6), (-25.5, -22.3),
         (-24, -20.9), (-48.9, 9), (-50.5, 7.6), (-55.8, 13.8), (-35.8, 30.9), (-30.5, 24.7), (-41.6, 15.2),
         (-23.2, -6.3), (-20.8, -6.2), (-19.2, -8.1), (-0.4, 9.1), (-5.1, 14.4), (-26.4, 37.5), (-27.5, 37.8),
         (-29.4, 39), (-30.4, 40.7), (-30.7, 42.4), (-30.4, 44.2), (-29.1, 46.1), (-27.4, 47.2), (-26.1, 47.5),
         (-24.5, 47.3), (-23.3, 46.8), (-21.9, 45.5), (-21.2, 44.2), (-21, 44.6), (-17, 42.3), (-14.5, 42.3),
         (-13.8, 43.1), (-11, 43.1), (-9.9, 41.6), (4.6, 41.8), (4.9, 43.8), (5.7, 45.3), (6.8, 46), (8.1, 46.5),
         (10, 46.3), (11.6, 45.3), (13.2, 45.3), (12.5, 44), (12.5, 42.4), (20.4, 42.3)]
# The Cour d'honneur.
COURT = [(38.6, 5.2), (41.6, 10.5), (40.7, 37.1), (21.5, 37.1), (21.4, 35.3), (10.8, 35.3), (10.9, 37.1), (-9.1, 36.8),
         (-11.6, 31.5), (0.3, 19.2), (2.8, 21.4), (9.8, 13.3), (10.4, 13.8), (11.4, 12.7), (14.6, 15.1), (18.5, 15.1),
         (21.4, 12.1), (21.4, 8), (19.1, 5.7), (19.4, 5.3), (19.1, 5.1), (20.2, 4), (19.7, 3.6), (25.1, -3.3),
         (25.6, -2.9), (25.8, -3.1)]


def draw(h):
    s = h.site(21)
    part = h.part

    def P(pts, base, top, roof=0, shape=''):
        return part(s.ring(pts), base, top, roof, shape)

    def tower(a, o, r, wall=21.0, dome=26.0, lantern=30.0):
        return [part(s.circle(a, o, r, 24), 0, dome, dome - wall, 'dome'),
                part(s.circle(a, o, 1.2, 12), dome, lantern, 2.0, 'dome')]

    p = []
    # Grand Chateau. The four round corner towers (mapped 26 m to the dome top, lanterns to 30 m).
    p += tower(-25.7, 42.8, 4.9)          # by the chapel, at the south
    p += tower(53.9, 42.2, 4.4)           # Tour de la Minerve, north-east
    p += tower(55.3, 4.0, 4.3)            # Rotonde de la Galerie de Peinture, north
    p += tower(45.9, -33.1, 4.4)          # Cabinet des Gemmes, north-west
    # The chapel: walls, a steep roof, and its fleche.
    chapel = [(-12.6, 31.6), (-9.5, 37.8), (-20.2, 43.1), (-23.4, 37.1)]
    p.append(P(chapel, 0, 33.0, 9.0, 'hipped'))
    p.append(part(s.box(-17.6, -15.2, 36.2, 38.6), 33.0, 45.0, 12.0, 'pyramidal'))
    # The entrance front: the two arcaded galleries and the domed gate pavilion between them.
    p.append(P([(10.8, 37.3), (10.8, 41.9), (4.6, 41.8), (-9.9, 41.6), (-9.5, 37.1)], 0, 15.0))
    p.append(P([(40.3, 37.3), (21.5, 37.3), (21.6, 41.7), (27.8, 41.9), (40.4, 42.3)], 0, 15.0))
    p.append(P([(21.4, 35.3), (21.6, 41.7), (21.5, 42.3), (20.4, 42.3), (12.5, 42.4), (10.8, 42.4), (10.8, 35.3)],
               0, 23.0, 6.0, 'dome'))
    # The round bastions either side of the entrance bridge.
    p.append(P([(12.4, 42.4), (10.7, 42.4), (10.8, 41.9), (4.6, 41.8), (4.9, 43.8), (5.7, 45.3), (6.8, 46),
                (8.1, 46.5), (10, 46.3), (11.6, 45.3), (12.4, 44)], 0, 9.0))
    p.append(P([(27.8, 41.9), (21.6, 41.7), (21.5, 42.3), (20.4, 42.3), (20.3, 45.1), (21.1, 46), (22.2, 46.4),
                (23.2, 46.6), (24.5, 46.6), (25.7, 45.9), (27.2, 44.4)], 0, 9.0))
    # The Logis wing, from the Minerve to the north tower, and its gallery on the court.
    p.append(P([(40.4, 29.3), (40.4, 37.3), (40.4, 42.3), (54.6, 42.3), (55, 5.3), (46.1, 5.1), (45.9, 29.5)],
               0, 26.0, 8.0, 'hipped'))
    p.append(P([(41.6, 10.5), (46.1, 5.1), (45.9, 29.5), (40.4, 29.3)], 0, 13.0))
    # The back: Galerie de Peinture, the range behind the court, the Tribune and the gallery beside it.
    p.append(P([(55.5, -0.3), (51.4, 0.5), (43.8, -28.2), (47.6, -29.2), (48, -27.6)], 0, 15.0))
    p.append(P([(29.9, -17.5), (28.6, -19.9), (36.3, -24.4), (43.4, -28.5), (44.3, -29.1), (45.7, -26.9)], 0, 15.0))
    p.append(P([(29.9, -17.5), (45.7, -26.9), (51.4, 0.5), (46.1, 5.1), (41.6, 10.5), (38.6, 5.2), (25.8, -3.1),
                (19.7, 3.6), (17.3, 4), (33.3, -15.8)], 0, 19.0, 3.0, 'hipped'))
    p.append(P([(43.7, -19.5), (41.8, -23), (38.4, -23.9), (34.9, -22.2), (33.7, -18.3), (35.7, -14.7), (39.2, -13.8),
                (42.7, -15.7)], 0, 26.0, 5.0, 'dome'))
    p.append(part(s.circle(38.7, -18.8, 1.4, 12), 26.0, 30.0, 2.0, 'dome'))
    # The west wing under its steep roof, the domed stair pavilion in the court corner, the clock turret, and the
    # gallery that runs on from the west wing to the chapel.
    p.append(P([(11.4, -3.4), (11.3, -3.8), (25.5, -22.2), (28.6, -19.9), (33.3, -15.8), (17.3, 4), (10.7, 12.2),
                (9.8, 13.3), (2.8, 21.4), (0.3, 19.2), (-5.1, 14.4), (-0.4, 9.1), (9.4, -1.4), (10, -1.3),
                (10.5, -1.5), (11, -1.8), (11.3, -2.3), (11.5, -2.8)], 0, 24.0, 8.0, 'hipped'))
    p.append(P([(17.3, 4), (19.1, 5.7), (21.4, 8), (21.4, 12.1), (18.5, 15.1), (14.6, 15.1), (11.4, 12.7),
                (10.7, 12.2)], 0, 22.0, 6.0, 'dome'))
    p.append(part(s.circle(9.8, -3.1, 1.7, 12), 0, 22.5, 2.0, 'dome'))
    p.append(P([(-5.1, 14.4), (0.3, 19.2), (-11.6, 31.5), (-12.6, 31.6), (-23.4, 37.1), (-26.4, 37.5)],
               0, 20.0, 6.0, 'hipped'))
    # Petit Chateau: the main block, its wing with the Galerie des Actions, the end pavilion, the small block at the
    # corner, and the low arcade on the Cour de la Capitainerie.
    p.append(P([(9.8, -2), (-12.7, -22.2), (-22.8, -11.3), (-0.4, 9.1)], 0, 24.5, 12.5, 'mansard'))
    p.append(P([(-48.7, 8.9), (-23.9, -20.8), (-19.1, -16.4), (-43.8, 12.9)], 0, 18.0, 6.0, 'gabled'))
    p.append(P([(-35.8, 30.9), (-30.5, 24.7), (-41.6, 15.2), (-43.3, 13.8), (-48.9, 9), (-50.5, 7.6), (-55.8, 13.8)],
               0, 24.5, 14.0, 'hipped'))
    p.append(P([(-18.3, -15.9), (-12.7, -22.2), (-19.3, -28.1), (-19.9, -28.6), (-25.5, -22.3), (-24, -20.9)],
               0, 24.5, 14.0, 'hipped'))
    p.append(P([(-19, -16.4), (-19.3, -8), (-20.8, -6.3), (-23.2, -6.3), (-41.6, 15.2), (-43.9, 13)], 0, 6.0))
    # Its mark: the entrance front, chapel spire at the left, the gate dome, the Tour de la Minerve at the right.
    mark = ['.#.........',
            '.#.........',
            '###......#.',
            '###...#.###',
            '###..######',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Terrasse du Connetable, looking west-north-west at the entrance front.
    return {'o': [s.ring(OUTER), s.ring(COURT)], 'p': p, 'v': 300, 'g': mark}
