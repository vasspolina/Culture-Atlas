"""Museum of Contemporary Art Busan (부산현대미술관), Eulsukdo, Saha-gu, Busan: completed 2017, opened 16 June 2018. No
architectural competition was held (VMSPACE). The architect is not named in the sources found. The north facade carries
Patrick Blanc's Vertical Garden: about 175 native Korean plant species on a concrete wall.

Published: total floor area 15,312 m2, site 29,900 m2, one storey below ground and three above (Segye Ilbo, VMSPACE).
Sources: OpenStreetMap way 554488408 ("부산 현대미술관", 5,460 m2), which is the outline `o` and the low base; Esri World
Imagery at zoom 19, which places every volume; and one Commons photograph (Jiihyun0313, Busan Biennale 2018). The
photograph shows a stone-clad ground storey with the glazed entrance under a canopy, and the green wall rising
just behind it. The aerial shows a narrow low roof strip in front of the big box's north face, so the photograph is
taken from the north side.

Volumes, all read from the aerial: the big gallery box, 61 by 29 m, with two rows of north-light skylights on its
roof; a light-roofed block in the middle of the west side; a grey-roofed block in the north-west with a planted
terrace along its west side; a low base with solar panels across the south. All heights are estimates. The box is
about 22 m: three tall gallery storeys, and the aerial shadow is about 32 m long on a winter image. The other heights
are guesses scaled to the photograph's ground storey (about 7 m).

Frame: h.site(90) at the pin: `along` runs east, `out` runs south, in metres.
"""

# OpenStreetMap way 554488408, [lon, lat].
OUTLINE = [[128.9422888, 35.1097402], [128.9421508, 35.1091067], [128.9427541, 35.1089974], [128.9429818, 35.1089562],
           [128.9430487, 35.1092261], [128.9431238, 35.1092163], [128.9431436, 35.1092695], [128.9432314, 35.1092718],
           [128.943313, 35.1092739], [128.9433084, 35.1095138], [128.9432299, 35.109514], [128.9427135, 35.1095155],
           [128.9426502, 35.1095157], [128.9426479, 35.1093272], [128.9425593, 35.1093378], [128.9426108, 35.1095416],
           [128.942613, 35.1096954], [128.9422888, 35.1097402]]

# (along, out) corners in metres, from the aerial.
BOX = [(-31.1, -10.7), (30.2, -10.7), (30.2, 18.6), (-31.1, 18.6)]          # the green-walled gallery box
CANOPY = [(-21.3, -14.3), (10.4, -14.3), (10.4, -10.7), (-21.3, -10.7)]     # entrance storey in front of its north face
SKY = [[(-28.2, -5.8), (0.7, -5.8), (0.7, -0.2), (-28.2, -0.2)],            # two rows of north-light skylights
       [(-28.2, 5.4), (0.7, 5.4), (0.7, 11.3), (-28.2, 11.3)]]
WEST = [(-62.8, -30.7), (-40.4, -30.2), (-44.0, 1.0), (-64.8, -0.2)]        # grey-roofed north-west block
TERRACE = [(-66.5, -29.5), (-61.6, -30.7), (-64.8, 12.0), (-71.4, 12.0)]   # planted terrace on its west side
MIDDLE = [(-60.4, -0.2), (-38.4, 1.0), (-40.9, 35.2), (-64.8, 34.0)]       # light-roofed block, west side


def draw(h):
    s = h.site(90)
    part = h.part
    p = [
        part(OUTLINE, 0, 7),                 # the low base: ground storey and the solar-panel roofs to the south
        part(s.ring(CANOPY), 0, 7.5),
        part(s.ring(TERRACE), 0, 9),
        part(s.ring(MIDDLE), 0, 15),
        part(s.ring(WEST), 0, 18),
        part(s.ring(BOX), 0, 22),
    ]
    for r in SKY:
        p.append(part(s.ring(r), 22, 23.5))
    # Its mark: the tall green box with its skylights, over the long low base.
    mark = ['...........',
            '....#.#....',
            '...#######.',
            '...#######.',
            '...#######.',
            '...#######.',
            '.#########.',
            '##########.',
            '###########']
    # Seen from the north-east, looking south-west at the Vertical Garden over the entrance.
    return {'o': [OUTLINE], 'p': p, 'v': 210, 'g': mark}
