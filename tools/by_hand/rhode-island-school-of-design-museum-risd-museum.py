"""RISD Museum, Providence: the joined museum buildings between Benefit Street and North Main Street.

Drawn: Pendleton House (Stone, Carpenter & Willson, 1906), the Eliza G. Radeke Building (William T. Aldrich, 1926), the
Daphne Farago Wing (Tony Atkin and Associates, 1993), the 1897 galleries behind the Waterman Building that join them,
the Chace Center (Rafael Moneo with Perry Dean Rogers, 2008) and the glazed bridge from the Chace Center to the
Radeke. Left out: the Waterman Building itself, Memorial Hall and the Metcalf Building, which are school buildings
OpenStreetMap maps on their own.

Footprints are OpenStreetMap's (ways 805019124, labelled "Farago Wing" but drawn round the whole joined block except
Pendleton House; 1032651556 Pendleton House; 1032446275 Chace Center; 1092675150 the bridge), which the Esri aerial
confirms once its offset of about 10 m is allowed for. Which volume is which comes from the aerial and from three
photographs on Wikimedia Commons: the Chace Center from North Main Street ("Museum of Art, RISD, Providence RI.jpg",
"RISD Museum of Art Chace Center entrance.jpg") and the Farago entrance on Benefit Street ("RISD Museum of Art Daphne
Farago Wing.jpg"). Published figures: the Radeke's six storeys built into the hill, the drop of about 12 m from
Benefit Street to North Main Street (Arquitectura Viva), the bridge at the Radeke's third floor. Every height is an
estimate from the photographs, measured from the ground at each volume's own foot, since the map stands the block on
flat ground: Chace Center 23 m over a 7.5 m brick base, Radeke galleries 17 m with their two roof lights, Pendleton
House 10 m to the eaves and 14 m to its flat-topped hipped roof, the Farago glass front 11 m under its curved roof.
The garden court that the Radeke wraps, south of Pendleton House, is left open.

Frame: `along` runs north-north-west with Benefit Street (bearing 339); `out` runs east-north-east, uphill to Benefit
Street (out = 38) from North Main Street (out = -46); the origin is the pin, on the Radeke's roof.
"""


FARAGO = [(24.7, 27.1), (24.6, 17.7), (11.2, 17.8), (11.2, 13.5), (-8.4, 13.7), (-8.2, 27.1), (-8.2, 33.0), (-17.6, 33.1),
          (-17.8, 13.8), (-19.4, 13.9), (-19.5, 5.5), (-17.2, 5.5), (-17.2, 1.6), (-17.3, -2.4), (-17.4, -11.6),
          (-17.9, -11.6), (-17.9, -13.1), (-15.6, -13.2), (-15.7, -14.5), (-11.5, -14.6), (-11.5, -13.1), (8.9, -13.5),
          (8.9, -15.2), (-2.4, -14.9), (-2.6, -25.0), (26.9, -25.6), (27.0, -20.8), (20.9, -20.6), (20.9, -13.1),
          (19.4, -13.1), (19.2, -5.2), (27.9, -5.1), (28.3, -24.5), (39.4, -24.3), (39.2, -13.8), (42.1, -13.8),
          (41.9, -2.7), (39.9, -2.7), (39.8, 0.3), (38.8, 0.3), (38.7, 5.3), (39.3, 5.3), (39.3, 4.4), (48.0, 4.6),
          (47.8, 13.5), (50.6, 13.6), (50.6, 17.9), (38.6, 17.7), (38.6, 20.6), (27.6, 20.4), (27.6, 22.2), (28.7, 22.2),
          (30.2, 23.7), (30.2, 25.6), (28.7, 26.4), (28.8, 27.0)]
PENDLETON = [(24.7, 27.1), (24.6, 17.7), (8.8, 17.8), (8.9, 26.9), (-8.2, 27.1), (-8.2, 33.0), (24.8, 33.1)]
CHACE = [(-42.2, -42.8), (-24.6, -46.5), (-24.5, -45.5), (-23.5, -32.7), (-22.1, -32.7), (-21.7, 2.7), (-41.1, 2.9),
         (-41.2, -8.2)]
BRIDGE = [(-17.3, -2.4), (-21.8, -2.4), (-21.7, 1.7), (-17.2, 1.6)]


def draw(h):
    s = h.site(339)
    part = h.part
    p = []
    # The joined block at its lowest: the links, the Benefit Street front south of the garden, the Radeke's lower wings.
    p.append(part(s.ring(FARAGO), 0, 8.0))
    # Pendleton House: the Benefit Street strip at the same height, the house itself under its hipped roof.
    p.append(part(s.ring(PENDLETON), 0, 8.0))
    p.append(part(s.box(8.8, 24.7, 17.7, 33.0), 0, 14.0, 4.0, 'hipped'))
    # The Radeke Building: its skylit top galleries west of the garden court, and the two long roof lights on them.
    p.append(part(s.box(-15.0, 22.0, -12.0, 13.5), 8.0, 17.0))
    p.append(part(s.box(-7.0, 19.0, -4.0, 3.5), 17.0, 18.8, 1.8, 'gabled'))
    p.append(part(s.box(-7.0, 19.0, 5.0, 12.0), 17.0, 18.8, 1.8, 'gabled'))
    # Its lower galleries stepping down the hill to the west.
    p.append(part(s.box(-11.0, 19.0, -25.0, -12.0), 8.0, 13.0))
    # The 1897 galleries behind the Waterman Building: the white-roofed block north of the court.
    p.append(part(s.box(27.9, 39.3, -24.4, 7.0), 8.0, 15.0))
    # The Farago Wing: the glass front set back from Benefit Street under its curved copper roof, and the block behind.
    p.append(part(s.box(38.7, 50.6, 4.5, 17.8), 8.0, 13.5, 2.5, 'round'))
    p.append(part(s.box(39.3, 48.0, -13.8, 4.5), 8.0, 10.5))
    # The Chace Center: the brick base on North Main Street, the glass box with its brick stair tower, the block behind.
    p.append(part(s.ring(CHACE), 0, 7.5))
    p.append(part(s.box(-41.0, -23.5, -44.0, -15.0), 7.5, 23.0))
    p.append(part(s.box(-27.5, -23.0, -44.5, -38.0), 7.5, 23.0))
    p.append(part(s.box(-41.0, -22.0, -15.0, 2.8), 7.5, 13.0))
    # The glazed bridge to the Radeke's third floor.
    p.append(part(s.ring(BRIDGE), 8.5, 12.5))
    outline = [s.ring(r) for r in (FARAGO, PENDLETON, CHACE, BRIDGE)]
    # Its mark: the Chace Center's striped glass box over the brick base, the stair tower beside it.
    mark = ['.#######.##',
            '.#.....#.##',
            '.#######.##',
            '.#.....#.##',
            '.#######.##',
            '.#.....#.##',
            '.#######.##',
            '###########',
            '#.........#',
            '#.###.....#',
            '###########']
    # Seen from North Main Street, looking up the hill past the Chace Center to the Radeke and Benefit Street.
    return {'o': outline, 'p': p, 'v': 69, 'g': mark}
