"""Musée National du Mali, Bamako (Jean-Loup Pivin, opened 8 March 1982; extended 2002 to 2003 with European Union money).

A walled compound at the foot of the Koulouba hill, between the Parc National and the road that bends round its south
side. It is not one building but a group of one-storey blocks in stabilised earth ("banco stabilisé"), rendered ochre,
with flat roofs behind parapets and rounded ends, a few walls standing up as rounded towers. Archnet describes the 1982
museum as a one-storey U-shaped exhibition building with two U-shaped blocks for stores, laboratories and offices; the
extension (opened 2003) is "conceived in the same spirit", with curved forms.

Sources: OpenStreetMap (the compound, way 149893028, tagged with the museum's Wikidata item Q1867505; eight building
ways inside it, one named "Salle d'exposition du Musée"); Esri World Imagery at zoom 19 (the plan, the brown pitched
roofs on the east, the D-shaped towers on the north cluster, the long white-roofed block that OpenStreetMap leaves out);
two photographs on Wikimedia Commons: "Musee Nationale du Mali.jpg" (2006, a rounded tower beside a flagstone court,
its wall stepping down to a lower parapet) and "Au Musée National du Mali - Bamako, MALI.jpg" (a parapet wall by a
parked van). Nothing published gives a height: the parapets (4.5 to 6 m) and towers (7.5 m) are estimated from those
two photographs against a person and a van; the brown roofs from the imagery. Footprints are OpenStreetMap's rings,
which sit within about 3 m of the imagery; the white block is traced from the imagery.

The record's pin (12.651, -7.996) is about 900 m south-southeast of the museum, in the city below; the model is drawn
where the museum stands, about 12.6585, -7.9995 (Wikipedia gives 12.658632, -7.999298).

`along` runs north-northeast (bearing 30), with the blocks' long sides; `out` runs east-southeast, square to it. Both
in metres from 12.6585, -7.9996.
"""

# OpenStreetMap's building rings, as (along, out).
EXTENSION = [(-32.1, 10.2), (-13.7, 15.4), (-11.2, 8.4), (-15.2, 6.6), (-13.5, -0.7), (-14.5, -2.5), (-18.5, -4.2),
             (-17.8, -5.8), (-12.4, -4.0), (-10.2, 0.4), (-6.4, -1.8), (-9.6, -8.1), (-8.0, -9.0), (-6.8, -7.6),
             (-4.2, -18.4), (-2.1, -18.0), (-2.0, -20.6), (-3.4, -20.9), (-1.8, -22.0), (-1.2, -23.3), (-1.8, -25.7),
             (-3.4, -27.3), (-1.8, -35.0), (-5.1, -36.2), (-4.8, -40.2), (-6.0, -41.3), (-7.6, -40.9), (-8.2, -40.2),
             (-11.5, -40.8), (-13.4, -34.2), (-15.4, -33.5), (-16.3, -27.2), (-14.8, -26.7), (-16.0, -23.0),
             (-18.5, -23.5), (-19.4, -17.5), (-27.3, -19.7), (-28.4, -18.4), (-33.4, -20.0), (-33.4, -21.6),
             (-34.6, -23.1), (-36.8, -23.7), (-38.3, -22.3), (-39.0, -20.4), (-40.9, -21.1), (-39.3, -25.7),
             (-39.7, -27.6), (-40.1, -28.6), (-41.2, -29.2), (-42.4, -28.5), (-43.2, -27.1), (-49.6, -28.9),
             (-51.2, -24.4), (-50.1, -22.1), (-52.3, -16.5), (-50.1, -15.2), (-50.6, -12.4), (-53.8, -13.4),
             (-54.3, -5.7), (-56.0, -4.8), (-54.1, -1.2), (-51.7, -2.3), (-50.5, -0.4), (-46.5, -2.6), (-48.7, -7.1),
             (-48.2, -9.9), (-46.6, -8.9), (-45.2, -9.7), (-45.0, -11.4), (-45.8, -13.5), (-47.4, -15.1),
             (-46.3, -18.5), (-42.4, -17.8), (-41.7, -15.7), (-39.4, -14.6), (-37.3, -15.2), (-34.0, -11.5),
             (-31.8, -11.4), (-30.6, -13.2), (-28.3, -12.6), (-29.5, -6.9), (-27.1, -3.6), (-27.1, -2.6),
             (-28.7, -2.3), (-30.1, -1.5), (-30.8, -0.3), (-30.2, 1.4), (-28.9, 2.2), (-29.3, 4.3), (-31.5, 3.9),
             (-32.7, 8.5)]
NORTH = [(15.7, -25.0), (12.9, -13.6), (15.0, -12.8), (15.7, -10.9), (15.3, -8.8), (13.4, -8.2), (11.7, -8.5),
         (6.7, -9.6), (5.0, -4.8), (-6.8, -7.6), (-4.2, -18.4), (-2.1, -18.0), (-0.7, -22.0), (1.6, -21.6), (3.6, -29.1)]
HALL = [(12.0, -39.7), (24.7, -35.6), (25.6, -32.7), (23.6, -30.6), (22.3, -30.2), (20.7, -23.9), (15.7, -25.0),
        (3.6, -29.1), (7.4, -42.5), (9.6, -42.5), (11.5, -41.9)]          # "Salle d'exposition du Musée"
EAST = [(36.6, 1.8), (31.9, 23.1), (30.2, 40.6), (13.0, 39.4), (14.9, 23.5), (21.5, 25.0), (22.6, 19.4), (15.8, 17.9),
        (19.9, -2.9)]
SHED = [(11.0, 43.1), (22.1, 60.3), (14.1, 65.5), (2.9, 48.3)]
SOUTH_U = [(-4.3, 35.2), (-5.3, 50.0), (-8.8, 49.8), (-10.3, 72.1), (-29.8, 70.8), (-29.4, 64.5), (-19.2, 65.1),
           (-19.0, 62.1), (-35.9, 61.0), (-35.1, 50.3), (-15.4, 51.6), (-15.2, 47.6), (-35.0, 46.3), (-34.4, 38.1),
           (-18.7, 39.2), (-18.4, 34.3)]
COURT_BLOCK = [(-37.4, 24.5), (-40.5, 59.9), (-52.2, 58.9), (-51.1, 46.0), (-56.5, 45.5), (-55.7, 36.8), (-59.3, 36.5),
               (-58.1, 22.7)]
# Not in OpenStreetMap: the long white-roofed block between the extension and the south U, with its wing to the east.
WHITE = [(-31.0, 17.5), (-4.5, 17.5), (-4.5, 33.5), (-12.5, 33.5), (-12.5, 25.5), (-31.0, 25.5)]


def draw(h):
    s = h.site(30, 12.6585, -7.9996)
    part = h.part
    p = []
    # The extension's galleries: the big cluster with lobed walls, its parapets about 5 m.
    p.append(part(s.ring(EXTENSION), 0, 5.0))
    # The north cluster and the exhibition hall: taller walls, about 6 m, with D-shaped towers standing above them.
    p.append(part(s.ring(NORTH), 0, 6.0))
    p.append(part(s.ring(HALL), 0, 6.0))
    for a, o, r in ((9.8, -40.0, 3.2), (22.3, -34.0, 3.2), (13.0, -11.0, 3.0), (-1.7, -14.2, 3.0), (-6.0, -38.5, 2.8)):
        p.append(part(s.circle(a, o, r, 20), 0, 7.5))
    # The east blocks: brown pitched roofs, two halves of one building, on a 4 m wall.
    # (Taken from OpenStreetMap's ring, which is turned about 16 degrees from the frame; a lower flat link between.)
    p.append(part(s.ring([(19.9, -2.9), (36.6, 1.8), (32.8, 19.0), (15.8, 17.9)]), 0, 5.4, 1.4, 'hipped'))
    p.append(part(s.ring([(14.9, 23.5), (31.9, 23.1), (30.2, 40.6), (13.0, 39.4)]), 0, 5.4, 1.4, 'hipped'))
    p.append(part(s.ring([(22.6, 17.9), (32.8, 19.0), (31.9, 23.1), (21.5, 25.0)]), 0, 3.6))
    p.append(part(s.ring(SHED), 0, 4.4, 1.0, 'gabled'))
    # The south U, the long white block and the block round a planted court: plain one-storey parapets.
    p.append(part(s.ring(SOUTH_U), 0, 4.5))
    p.append(part(s.ring(WHITE), 0, 4.8))
    p.append(part(s.ring(COURT_BLOCK), 0, 4.5))
    outline = [s.ring(r) for r in (EXTENSION, NORTH, HALL, EAST, SHED, SOUTH_U, WHITE, COURT_BLOCK)]
    # Its mark: the rounded tower from the photograph, its wall stepping down to a long parapet.
    mark = ['.####......',
            '######.....',
            '######.....',
            '######.....',
            '###########',
            '###########',
            '###########',
            '###########']
    # The camera looks west-northwest across the inner court at the towers of the north cluster.
    return {'o': outline, 'p': p, 'v': 300, 'g': mark}
