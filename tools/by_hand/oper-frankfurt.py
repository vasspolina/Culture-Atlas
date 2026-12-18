"""Oper Frankfurt, in the Staedtische Buehnen on Willy-Brandt-Platz, Frankfurt am Main (Schauspielhaus by Heinrich
Seeling, 1902, rebuilt as the opera 1949 to 1951; the double theatre with the glass foyer by Otto Apel, Hannsgeorg
Beckert and Gilbert Becker, 1959 to 1963; the opera's stage house rebuilt after the fire of 1987, reopened 1991; the
workshop wing on Neue Mainzer Strasse 2010; the Schauspiel's stage tower raised 2009 to 2011).

OpenStreetMap outlines the whole block well (relation 1129917, "Staedtische Buehnen Frankfurt", with its three small
light wells) but stands it at one height of three storeys. The outline is kept. Heights come from the longitudinal
section through the opera in the city's survey of 2017 (Bestandsaufnahme und Bewertung, PFP Planungs GmbH, plan
LS B0 15001, measured off the drawing at about 17 px per metre: stage tower about 38 m, rear stage about 29.5 m,
auditorium roof about 22.5 m, foyer cornice about 14 m, rear block about 18 m with a top storey to about 26 m), which
also gives the plot as about 112 by 115 m, the opera in the west half and the Schauspiel in the east. Positions of
the stage towers and the workshop wing are taken from aerial imagery (Esri World Imagery, corrected for its lean,
calibrated on the Eurotower) and photographs on Wikimedia Commons: the glass front from Willy-Brandt-Platz (2017),
the west side over the Untermainanlage from a tower (2013), the north-west corner, the Hofstrasse back, the
south-east corner, and Neue Mainzer Strasse from the south. The opera's stage tower carries a curved shoulder that
falls to the south over the rear stage; here it is stepped. The Schauspiel's tower height (32 m) and the workshop
wing (26 m, seven storeys in the photograph) are estimates; no figure was found published.

`along` runs north-east along the glass front on Willy-Brandt-Platz, from the west corner on the Untermainanlage
(along = 0) to Neue Mainzer Strasse (along = 116); `out` runs south-south-east into the block, to Hofstrasse
(out = 120). The opera's axis lies near along = 30.
"""


def draw(h):
    s = h.site(61.7, 50.1085346, 8.6731712)
    part = h.part
    outer = [[8.6746482, 50.1078232], [8.6740215, 50.1076071], [8.673863, 50.1077951], [8.6738011, 50.1077735],
             [8.6737748, 50.1078047], [8.6737991, 50.1078129], [8.6735647, 50.1080913], [8.6735198, 50.1080759],
             [8.6734957, 50.1081049], [8.6734729, 50.1081315], [8.673519, 50.1081473], [8.6733631, 50.1083327],
             [8.6733879, 50.1083415], [8.6733819, 50.1083476], [8.6733641, 50.1083678], [8.6733537, 50.1083787],
             [8.6733142, 50.1083644], [8.6732259, 50.1084653], [8.6731712, 50.1085346], [8.6735338, 50.1086607],
             [8.6740753, 50.1088497], [8.6743343, 50.1089401], [8.6746037, 50.1090317], [8.6747109, 50.1089028],
             [8.6746719, 50.1088883], [8.6746982, 50.1088564], [8.6747279, 50.1088665], [8.6747472, 50.1088433],
             [8.6748387, 50.1087339], [8.674973, 50.1084959], [8.6751069, 50.1082593], [8.6752368, 50.1080271],
             [8.6747093, 50.1078439], [8.6747021, 50.1078527], [8.6746742, 50.1078433], [8.6746409, 50.1078323],
             [8.6746482, 50.1078232]]
    wells = [[[8.6741032, 50.108639], [8.6739925, 50.1086004], [8.6740992, 50.1084696], [8.6741697, 50.1084942],
              [8.6741142, 50.1085623], [8.6741555, 50.1085762], [8.6741032, 50.108639]],
             [[8.6744249, 50.1083761], [8.6744166, 50.1083865], [8.6743448, 50.1083622], [8.6743906, 50.1083072],
              [8.6744428, 50.1083255], [8.6744727, 50.1082914], [8.6745379, 50.1083147], [8.6744724, 50.1083925],
              [8.6744249, 50.1083761]],
             [[8.6747202, 50.1081768], [8.6746892, 50.1082134], [8.6747146, 50.1082221], [8.674746, 50.1081856],
              [8.6747202, 50.1081768]]]
    outline = [outer] + wells

    # The whole block to the foyer's cornice.
    p = [[outline, 0, 14.5, 0, '', None, 0]]
    # The storeys above it, set back from the glass front and the street sides (the east side slants).
    p.append(part(s.ring([(3, 5), (112, 5), (112, 37), (101, 116), (4, 116)]), 14.5, 19.0))
    # Opera: the auditorium block behind the foyer.
    p.append(part(s.box(14, 44, 17, 48), 19.0, 22.5))
    # Opera: the stage tower, and its curved shoulder falling south over the rear stage.
    p.append(part(s.box(15, 44, 48, 76), 19.0, 38.0))
    for o0, o1, top in ((76, 80, 37.3), (80, 84, 36.0), (84, 87, 34.4), (87, 90, 32.6), (90, 94, 29.5)):
        p.append(part(s.box(15, 44, o0, o1), 19.0, top))
    # The rear block on Hofstrasse with its glazed top storey.
    p.append(part(s.box(4, 50, 96, 116), 19.0, 21.0))
    p.append(part(s.box(6, 48, 99, 114), 21.0, 26.0))
    # Schauspiel: auditorium block and the raised stage tower.
    p.append(part(s.box(64, 92, 16, 38), 19.0, 21.5))
    p.append(part(s.box(63, 90, 38, 63), 19.0, 32.0))
    # The workshop wing of 2010 on Neue Mainzer Strasse and Hofstrasse.
    p.append(part(s.ring([(52, 80), (108, 80), (102.5, 116), (52, 116)]), 19.0, 26.0))
    # Its mark: the glass front with the opera's stage tower and its curved shoulder behind.
    mark = ['...####....',
            '...#####...',
            '...######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.#...#...#.']
    # Seen from Willy-Brandt-Platz, looking south-south-east at the glass foyer.
    return {'o': outline, 'p': p, 'v': 152, 'g': mark}
