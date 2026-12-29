"""Schloss Trautenfels, Stainach-Puergg: a three-storey castle round the stump of a square medieval tower, standing on a ring of
bastions on its hill in the Enns valley. Two hipped wings reach forward beside the court; a round stair tower stands at the
north-west corner, a gatehouse and a long low range on the outer wall.

Measured: plan and all heights, from Styria's open 0.5 m lidar (surface and terrain, gis.stmk.gv.at). Level 0 is 664.7 m
above the sea, the foot of the bastions on the entrance side; the walls of the bastions rise 10 m from there, the court is
at 11 m, the eaves at 29, the ridges at 33.6, the square tower at 42. OpenStreetMap maps the castle some 4 m off, so the
places are the lidar's. A building crane crosses the lidar picture; its readings are left out.
Seen in photographs: the castle from the air from the east and from the south, the entrance side, the valley side.
The present form dates from the rebuilding completed in 1670 to 1672 (Austria-Forum).
Estimated: the edge of the tower's roof, the lean of the bastion walls (drawn upright). The hill below the bastions is left
out, as are dormers, parapets, roof lights, the west bridge and the small walls of the outer ward.

`along` runs east-north-east with the long north side (bearing 77); `out` runs south-south-east, towards the court.
"""


def draw(h):
    s = h.site(77, 47.518713, 14.081477)
    b, part, ring = s.box, h.part, s.ring
    ward = [(-43.5, -17.5), (-41.5, -20.0), (-19.5, -18.3), (-19.2, -16.6), (19.5, -16.6), (19.5, -19.3), (41.0, -21.3), (42.5, -20.5),
            (41.0, -12.2), (36.0, -12.0), (41.0, -5.5), (46.0, -5.7), (57.5, 1.0), (57.0, 3.0), (48.5, 8.6), (43.0, 7.0), (40.3, 13.0),
            (45.0, 13.8), (50.0, 21.5), (48.0, 23.3), (28.5, 21.0), (27.3, 17.5), (-20.0, 16.6), (-20.3, 19.0), (-43.0, 20.0), (-46.5, 17.0),
            (-40.5, 3.0), (-40.2, -0.7)]
    # The bastions, the court, and the higher terrace along the north side with the west bastion's garden.
    p = [part(ring(ward), 0, 10.0),
         part(ring([(-40.2, -0.7), (-40.5, 3.0), (-46.5, 17.0), (-43.0, 20.0), (-20.3, 19.0), (-20.0, 16.6), (7.4, 17.0), (7.3, 11.0), (8.5, 0.0)]), 10.0, 11.0),
         part(ring([(-43.5, -17.5), (-41.5, -20.0), (-19.5, -18.3), (-19.2, -16.6), (15.6, -16.6), (15.6, -11.0), (-27.0, -11.0), (-27.5, -0.7), (-40.2, -0.7)]), 10.0, 14.6)]
    # The castle's walls, all to one eave.
    body = [(-27.8, -11.8), (17.6, -11.7), (22.7, 9.3), (8.5, 9.6), (8.3, 5.3), (-10.6, 5.3), (-10.0, 11.8), (-24.7, 11.6)]
    p.append(part(ring(body), 10.0, 28.8))

    def roof(r, top, shape, base=28.8):
        p.append(part(ring(r), base, top, round(top - base, 1), shape))

    # The roofs: two hipped wings, a steep narrow roof along the north side, one along the court, a flat valley between them.
    roof([(-27.8, -11.8), (-11.4, -11.8), (-10.0, 11.8), (-24.7, 11.6)], 33.6, 'hipped')
    roof([(6.0, -11.8), (17.6, -11.7), (22.7, 9.3), (8.4, 9.6)], 33.6, 'hipped')
    roof([(-21.5, -11.8), (13.0, -11.7), (13.0, -6.2), (-21.5, -6.2)], 33.5, 'gabled')
    roof([(-19.0, -3.3), (15.0, -3.3), (15.0, 5.3), (-19.0, 5.3)], 33.6, 'gabled')
    p.append(part(b(-19.0, 13.0, -7.6, -1.6), 28.8, 31.2))
    # The old square tower in the middle, under a low spreading roof.
    p.append(part(ring([(-3.3, -5.6), (3.4, -5.8), (4.3, -1.3), (-2.4, -1.1)]), 28.8, 40.4))
    roof([(-3.9, -6.2), (3.9, -6.4), (4.9, -0.7), (-2.9, -0.5)], 42.2, 'pyramidal', 40.4)
    # The round stair tower, flat-topped.
    p.append(part(s.circle(-28.3, -11.2, 2.7, 20), 10.0, 36.0))
    # The stair porch on the entrance side.
    p.append(part(ring([(18.6, -5.0), (23.2, -4.7), (24.4, 1.4), (20.5, 1.8)]), 10.0, 18.7))
    # The gatehouse between two bastions, the range on the outer wall and its end pavilion.
    gate = [(31.3, 3.3), (43.0, 7.0), (40.6, 13.1), (28.6, 9.1)]
    p.append(part(ring(gate), 0, 13.6))
    roof(gate, 17.5, 'hipped', 13.6)
    long = [(7.3, 10.9), (31.0, 11.3), (31.0, 17.8), (7.4, 17.1)]
    p.append(part(ring(long), 0, 14.2))
    roof(long, 17.0, 'gabled', 14.2)
    end = [(27.3, 12.0), (34.8, 12.2), (36.8, 22.0), (28.4, 21.2)]
    p.append(part(ring(end), 0, 14.2))
    roof(end, 17.8, 'hipped', 14.2)
    # Its mark: the square tower over the long eaves, the round tower at one side, the bastions below.
    mark = ['.....###...',
            '.....###...',
            '.#...###...',
            '.#.#######.',
            '.##########',
            '.##.#.#.#.#',
            '.##########',
            '.##.#.#.#.#',
            '###########',
            '###########',
            '###########']
    # From the south-east: the court between the wings, the gate and the bastions in front.
    return {'o': [ring(ward)], 'p': p, 'v': 320, 'g': mark}
