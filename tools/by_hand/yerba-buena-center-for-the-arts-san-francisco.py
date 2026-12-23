"""Yerba Buena Center for the Arts, San Francisco: the Theater (now the Blue Shield of California Theater), 700 Howard
Street at Third Street, by James Stewart Polshek and Partners (Todd Schliemann), 1993. The record's pin stands inside
this building; Fumihiko Maki's Galleries building to the north-west (OSM way 24563073) is not drawn here.

Sources: Esri World Imagery at zoom 19 and 20 (the roof plan: a stage house with four skylights, the audience chamber
beside it, the glass lobby box on Howard Street with its red canopy, a lower back-of-house wing towards Third Street
with two roof boxes); the photographs "YBCA Novellus Theater main entrance.JPG" (the Howard Street glass lobby, the
grey panel tower to its left, the dark tiled chamber behind) and the Library of Congress photograph of the west side
(the translucent screen and balcony over the garden-side entrance), both via Wikipedia; Ennead's project page (stage
house and audience chamber "locked together" at the proscenium; lobby and upper lobby added as separate forms) and
YBCA's venue page (proscenium 44 ft wide by 33 ft high; stage 43 ft deep by 93 ft wide).
OpenStreetMap's outline (way 24563077, height 36 m) is larger than the building in the imagery and sits several
metres off it, so the plan here is my own, taken from the roofs in the imagery.
Published: the stage's 93 ft by 43 ft (28 x 13 m), which matches the stage-house block measured (30 x 15 m), and the
33 ft (10 m) proscenium. Estimated: every height. The stage house at 27 m (about two and a half proscenium heights,
and twice the lobby's shadow in the imagery); the audience chamber at 20 m (scaled from the door in the west-side
photograph); the proscenium joint at 17 m; the glass lobby at 13.5 m and the grey tower beside it at 12 m (scaled from
the doors in the Howard Street photograph); the back-of-house wing at 11 m with roof boxes to 15 m.
`along` runs south-east, parallel to Third Street (bearing 135), from the pin; `out` runs south-west, parallel to
Howard Street's frontage, towards Fourth Street. Howard Street lies beyond along = 23.
"""


def draw(h):
    s = h.site(135)
    P = h.part
    p = [
        P(s.box(-28, 17, -33, -17), 0, 11),            # back-of-house wing towards Third Street
        P(s.box(-12.3, -5.9, -31, -25), 11, 15),       # roof boxes on it
        P(s.box(-3.3, 3, -31, -25), 11, 15),
        P(s.box(-24, -15.6, -17, -3), 0, 9),           # low north-west wing
        P(s.box(-15.7, 14.8, -17, -2.3), 0, 27),       # stage house
        P(s.box(-8, -3, -12, -7), 27, 28.2),           # skylights on it
        P(s.box(4, 9, -12, -7), 27, 28.2),
        P(s.box(-15.6, 12, -2.3, 3.2), 0, 17),         # proscenium joint
        P(s.box(-15.8, 8.5, 3.2, 27), 0, 20),          # audience chamber, dark tile
        P(s.box(8.5, 11, 3.2, 21), 0, 9),              # link to the lobby
        P(s.box(11, 22.5, 9.5, 21), 0, 13.5),          # glass lobby on Howard Street
        P(s.box(16.5, 21, 21, 29), 0, 12),             # grey panel tower beside it
        P(s.box(21.5, 27.5, 9, 14), 4.2, 4.6),         # red canopy
    ]
    o = [s.ring([(-28, -33), (17, -33), (17, -17), (14.8, -17), (14.8, -2.3), (12, -2.3), (12, 3.2), (11, 3.2),
                 (11, 9.5), (22.5, 9.5), (22.5, 21), (21, 21), (21, 29), (16.5, 29), (16.5, 21), (8.5, 21),
                 (8.5, 27), (-15.8, 27), (-15.8, -3), (-24, -3), (-24, -17), (-28, -17)])]
    # The Howard Street front faces south-east: the camera looks north-west.
    g = ['..#######..',
         '..#######..',
         '#########..',
         '#.#########',
         '#.#.#.#.#.#',
         '#.#########',
         '#.#.#.#.#.#',
         '#.#########',
         '#.##.....#.',
         '#.#..#.#.#.',
         '###########']
    return {'o': o, 'p': p, 'v': 315, 'g': g}
