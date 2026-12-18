"""Deutsches Theater and Kammerspiele, Schumannstrasse 13a and 14a, Berlin.

The main house went up in 1849 and 1850 to Eduard Titz's design for Friedrich Wilhelm Deichmann and opened as the
Friedrich-Wilhelm-Staedtisches Theater. Deichmann built a ballroom on the plot next door at the same time. William
Mueller turned it into the Kammerspiele, which opened under Max Reinhardt in 1906. Both houses face south onto the
forecourt off Schumannstrasse, where the busts of Reinhardt and Brahm stand. The front of the main house has two
storeys and an attic under a pediment that spans the whole width. On the Kammerspiele's west front a low gable sits on
three storeys of shuttered windows.

Sources: OpenStreetMap (ways 1083473931 for the Deutsches Theater and 23129534 for the Kammerspiele, with their building
parts). The OSM theatre nodes for both houses carry Wikidata Q703955. I also used the Wikimedia Commons lead photograph
of the two fronts from the forecourt ("Deutsches Theater und Kammerspiele 04", 2011) and Esri satellite imagery.
OpenStreetMap mapped the outlines well. Every part either had a default 9.6 m height or 30 m, and the 30 m was right
only for the stage house. The outlines and part rings are kept as mapped. The heights are mine:
  - stage house 30 m: this is OpenStreetMap's height tag. The satellite view shows a flat white roof, not the mapped
    gable.
  - main front 14.5 m to the cornice, pediment to 18.5 m, hipped roof behind it to 19 m: estimates from the photograph,
    scaled by its 17.5 m mapped width.
  - shuttered block east of the front (over the auditorium), with a slate roof rising behind it: eaves 14 m, top 21 m,
    estimated.
  - east wing on the forecourt (4 storeys and a tiled hipped roof): eaves 14.5 m, top 19 m, estimated.
  - Kammerspiele: eaves 13 to 14 m, its west gable to 16.5 m, the end block with a mansard to 17.5 m. All estimated
    from the photograph. A second 30 m mapped part over the end block does not show in any photograph, so it is drawn
    at the height of its neighbours.
  - the flat L-shaped block at the back to the east: 13 m, a guess. It is not visible in the photograph.
`along` runs east-north-east along the main front, from its south-west corner at the Kammerspiele joint (bearing 75.3).
`out` runs south-south-east, into the forecourt, so the buildings stand at out < 0.
"""

DT = [[13.381712,52.52446],[13.381805,52.524245],[13.381808,52.524239],[13.381849,52.524245],[13.381875,52.524249],[13.381929,52.524258],[13.381982,52.524267],[13.382008,52.524271],[13.382059,52.524279],[13.382056,52.524286],[13.382234,52.524315],[13.382286,52.524199],[13.382321,52.524121],[13.382357,52.524041],[13.382589,52.52408],[13.382558,52.524156],[13.382494,52.524146],[13.38243,52.524298],[13.382492,52.524307],[13.382471,52.524351],[13.382647,52.52438],[13.382934,52.524426],[13.383014,52.524439],[13.38312,52.524457],[13.383096,52.524509],[13.3831,52.52451],[13.383014,52.524696],[13.382683,52.52464],[13.382661,52.52469],[13.38264,52.524688],[13.382631,52.524704],[13.382609,52.524702],[13.382603,52.524714],[13.382538,52.524705],[13.382531,52.524719],[13.382518,52.524717],[13.382518,52.524715],[13.382157,52.524658],[13.382156,52.524661],[13.382144,52.524659],[13.382157,52.524629],[13.382032,52.52461],[13.382039,52.52459],[13.381743,52.524543],[13.381765,52.524492],[13.381702,52.524482],[13.381712,52.52446]]
KS = [[13.381712,52.52446],[13.3817,52.524459],[13.381702,52.524453],[13.381652,52.524446],[13.38165,52.524451],[13.381638,52.524449],[13.381624,52.524482],[13.381426,52.524451],[13.38144,52.524418],[13.381391,52.52441],[13.381394,52.524405],[13.381348,52.524397],[13.381346,52.524403],[13.381333,52.524401],[13.381324,52.524421],[13.381121,52.524388],[13.38113,52.524368],[13.381133,52.524362],[13.381088,52.524355],[13.381085,52.524361],[13.380885,52.524329],[13.38087,52.52436],[13.380663,52.524327],[13.380677,52.524296],[13.38067,52.524294],[13.380673,52.524288],[13.380629,52.524281],[13.380626,52.524288],[13.380485,52.524266],[13.380488,52.524259],[13.380445,52.524251],[13.380441,52.524258],[13.380424,52.524255],[13.38049,52.524051],[13.380501,52.524021],[13.380574,52.524033],[13.380701,52.524051],[13.380694,52.524066],[13.380772,52.524079],[13.380857,52.524093],[13.380893,52.524099],[13.381014,52.524118],[13.381078,52.524128],[13.381115,52.524134],[13.381335,52.52417],[13.381445,52.524187],[13.381472,52.524191],[13.38155,52.524205],[13.381552,52.524198],[13.381563,52.5242],[13.381634,52.524211],[13.381705,52.524223],[13.381713,52.524224],[13.38171,52.524231],[13.381805,52.524245],[13.381712,52.52446]]
FRONT = [[13.381702,52.524482],[13.381765,52.524492],[13.38196,52.524518],[13.382035,52.524336],[13.382056,52.524286],[13.382059,52.524279],[13.381808,52.524239],[13.381805,52.524245],[13.381753,52.524365],[13.381702,52.524482]]
AUDIT = [[13.38196,52.524518],[13.381957,52.524528],[13.382256,52.524572],[13.382338,52.524381],[13.382213,52.524363],[13.382035,52.524336],[13.38196,52.524518]]
STAGE = [[13.382256,52.524572],[13.382569,52.524622],[13.382651,52.524431],[13.382384,52.524388],[13.382338,52.524381],[13.382256,52.524572]]
EAST_N = [[13.382651,52.524431],[13.382989,52.524488],[13.383014,52.524439],[13.38312,52.524457],[13.383096,52.524509],[13.3831,52.52451],[13.383014,52.524696],[13.382683,52.52464],[13.382569,52.524622],[13.382651,52.524431]]
EAST_S = [[13.382471,52.524351],[13.382405,52.52434],[13.382384,52.524388],[13.382651,52.524431],[13.382989,52.524488],[13.383014,52.524439],[13.382934,52.524426],[13.382647,52.52438],[13.382471,52.524351]]
WING_S = [[13.382589,52.52408],[13.382558,52.524156],[13.382494,52.524146],[13.382321,52.524121],[13.382357,52.524041],[13.382589,52.52408]]
WING = [[13.382494,52.524146],[13.38243,52.524298],[13.382492,52.524307],[13.382471,52.524351],[13.382405,52.52434],[13.382384,52.524388],[13.382338,52.524381],[13.382213,52.524363],[13.382234,52.524315],[13.382321,52.524121],[13.382494,52.524146]]
KS_HALL = [[13.381445,52.524187],[13.381394,52.524309],[13.381583,52.524338],[13.381753,52.524365],[13.381805,52.524245],[13.38171,52.524231],[13.38155,52.524205],[13.381472,52.524191],[13.381445,52.524187]]
KS_WEST = [[13.381583,52.524338],[13.381546,52.524426],[13.381394,52.524405],[13.381348,52.524397],[13.381227,52.524378],[13.381264,52.524295],[13.381093,52.524269],[13.381097,52.524262],[13.381064,52.524257],[13.381115,52.524134],[13.381335,52.52417],[13.381445,52.524187],[13.381394,52.524309],[13.381583,52.524338]]
CANOPY = [[13.381563,52.5242],[13.381634,52.524211],[13.381705,52.524223],[13.381726,52.524175],[13.381583,52.524152],[13.381563,52.5242]]
KS_END = [[13.380841,52.524222],[13.381064,52.524257],[13.381115,52.524134],[13.381078,52.524128],[13.381014,52.524118],[13.380893,52.524099],[13.380841,52.524222]]


def draw(h):
    part = h.part
    # The main front: its south-west corner, where it meets the Kammerspiele.
    s = h.site(75.3, 52.524239, 13.381808)
    # The Kammerspiele's west front: its south-west corner.
    k = h.site(75.3, 52.524134, 13.381115)
    p = [
        # The two houses' outlines at a low height, filling the gaps between the parts.
        part(DT, 0, 9.0),
        part(KS, 0, 12.0),
        # Deutsches Theater: the front house under a hipped roof.
        part(FRONT, 0, 19.0, 4.5, 'hipped'),
        # The pediment across the front, its gable facing the forecourt.
        [[s.box(0, 17.4, -2.0, 0)], 0, 18.5, 4.0, 'gabled', None, 1],
        # East of the front: the shuttered block over the auditorium, with a slate roof rising behind it.
        part(AUDIT, 0, 21.0, 7.0, 'hipped'),
        # The stage house, with a flat roof.
        part(STAGE, 0, 30.0),
        # The east wing along the forecourt, four storeys with a tiled hipped roof.
        part(WING, 0, 19.0, 4.5, 'hipped'),
        part(WING_S, 0, 19.0, 4.5, 'hipped'),
        # The flat block at the back to the east.
        part(EAST_N, 0, 13.0),
        part(EAST_S, 0, 13.0),
        # Kammerspiele: the east block next to the main house, with a low gabled roof.
        part(KS_HALL, 0, 16.0, 3.0, 'gabled'),
        # The west block, with a low gable over its front.
        part(KS_WEST, 0, 14.0),
        [[k.box(0, 22.9, -2.0, 0)], 0, 16.5, 2.5, 'gabled', None, 1],
        # The glass canopy over the Kammerspiele's door.
        part(CANOPY, 3.6, 4.2),
        # The end block to the west, with a mansard roof.
        part(KS_END, 0, 17.5, 3.5, 'mansard'),
    ]
    # Its mark: the pediment over the two-storey front, the big arched windows and the door.
    mark = ['.....#.....',
            '...##.##...',
            '.##.....##.',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.........#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########']
    # From the forecourt, looking north-north-west at the two fronts.
    return {'o': [DT, KS], 'p': p, 'v': 345, 'g': mark}
