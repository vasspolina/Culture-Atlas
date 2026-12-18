"""Nafasi Art Space, Eyasi Road, Mikocheni B light industrial area, Dar es Salaam (an artists' centre founded 2008 in a
former industrial compound; no architect is recorded: the buildings are plain industrial sheds and a steel stage
canopy, with studios made from shipping containers).

Where it stands. OpenStreetMap's area named "Nafasi Art Space" (way 1137577719), on which the record's pin sits, is a
haulage yard full of lorries and trailers in both the Esri and the Bing satellite views, with no trees and no stage.
Nafasi's own "Map to Nafasi" (its contact page) puts it on the north side of Eyasi Road, between TV One and Hekima
Garden, and Google's place for it (via Wanderlog: -6.764118, 39.241505) falls on the next compound east of that yard:
a walled, tree-filled plot with a lawn on Eyasi Street, which fits Nafasi's photographs (the open stage canopy among
tall trees, palms and a water tank, "a large outdoor compound"). That compound is drawn; the pin lies about 105 m
west-north-west of it, in the lorry yard.

Sources: OpenStreetMap's footprints of the three roofed buildings in that compound (ways 866875229, 524394334,
524394333), checked against the Esri satellite view; Nafasi's photographs "Nafasi-Art-Space-stage.jpg" and
"Nafasi-Art-Space-stage-2.jpg" (the stage under a gabled steel-truss canopy open on all sides); descriptions on
Nafasi's site, Google Arts & Culture and Contemporary And (an old warehouse holding studios, a great hall, an outdoor
stage, container studios). Published: nothing dimensional. Estimated: every height. The canopy (17 by 22 m on the map)
is taken to be the stage seen in the photographs, its eaves about 5.5 m and ridge 8 m judged from the trusses against
the loudspeakers; the pale-roofed hall north of it (26 by 14 m), taken to be the old warehouse, has eaves about 4.5 m
and ridge 7 m from its shadow; the long low roof on the east wall (63 by 8 m) is drawn as a 3.2 m shed, which may be
the row of container studios or may belong to the neighbour.

`along` runs north-east (bearing 42) along the canopy's short side, from its south-west corner; `out` runs south-east,
toward Eyasi Street's eastern end. The canopy fills along 0 to 17, out 0 to 22; the hall stands at along 40 to 67.
"""

CANOPY = [(0.0, 0.0), (17.2, 0.0), (17.2, 21.6), (0.0, 21.6)]
HALL = [(40.0, 5.9), (66.3, 4.2), (67.2, 17.8), (40.8, 19.5)]
SHED = [(84.8, 21.8), (85.4, 30.0), (22.5, 34.7), (21.9, 26.5)]


def draw(h):
    s = h.site(42, -6.76409, 39.2414381)
    part = h.part
    p = []
    # The stage canopy: a gabled roof on steel posts, open on every side; the ridge runs out, toward the stage.
    p.append(part(s.box(0, 17.2, 0, 21.6), 5.0, 8.0, 2.5, 'gabled'))
    for a in (0.0, 16.6):
        for o in (0.0, 5.4, 10.8, 16.2, 21.0):
            p.append(part(s.box(a, a + 0.6, o, o + 0.6), 0, 5.0))
    # The stage platform under the canopy's far end.
    p.append(part(s.box(1.5, 15.7, 17.0, 21.0), 0, 1.0))
    # The old warehouse: a pale gabled shed, its ridge along its length.
    p.append(part(s.ring(HALL), 0, 7.0, 2.5, 'gabled'))
    # The long low roof along the east wall.
    p.append(part(s.ring(SHED), 0, 3.2))
    # Its mark: the open stage canopy, a gable on posts over the stage.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '.#.......#.',
            '.#.......#.',
            '.#.......#.',
            '.#########.',
            '.#########.']
    # Looking north-east from the lawn by Eyasi Street, into the canopy and at the hall behind it.
    return {'o': [s.ring(CANOPY), s.ring(HALL), s.ring(SHED)], 'p': p, 'v': 40, 'g': mark}
