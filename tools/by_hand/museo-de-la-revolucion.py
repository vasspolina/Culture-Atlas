"""Museo de la Revolucion: the former Presidential Palace, Refugio 1, between Avenida de las Misiones and Zulueta,
Old Havana. Designed by Rodolfo Maruri and Paul Belau, built 1913 to 1920 (inaugurated 31 January 1920), interiors by
Tiffany Studios; museum since 1974. An eclectic stone block of four storeys round a central patio, its front to the north
on Refugio and the Parque 13 de Marzo, with an arcaded loggia carrying a terrace, and a tiled dome on a columned drum
rising from the north half of the block. The Granma Memorial stands behind it, across Colon.

Sources: English Wikipedia and EcuRed (architects, dates, four floors plus the dome, the fourth floor added later, the
patio, the northern terrace, the steel dome clad in glazed tiles); an Archiseek photograph of the north front (arcaded
loggia, two storeys of tall arched windows, an attic balustrade, corner turrets, the dome behind); an Encircle Photos
view of the dome (square base, drum of paired columns, ribbed tiled dome, lantern); OpenStreetMap way 23872614 (tagged
"Museo de la Revolucion", 4 levels), whose outline is kept, and its dome parts for the dome's place; Esri aerial
imagery, which lines up with that outline and shows the ranges round one patio south of the dome and the projecting
north front.
Published: the dates, four floors, the plan round a patio. Measured from the outline and imagery: the 53 by 40 m block,
the 33 m wide north projection, the patio (about 22 by 13 m), the dome's centre. Estimated from the photographs: the
loggia at 8.5 m, the main cornice at 20 m, the attic at 23.5 m, the dome's square base 26 m, drum 13 m across to 33.5 m,
the dome to 38.5 m and the lantern to 42.5 m (OpenStreetMap's 32 m is lower than the photographs show).
`along` runs east along the Refugio front (bearing 97.5), `out` south into the block, both from the north-west corner of
the main block. The pin (along 26.6, out 19.5) is in the patio.
"""


def draw(h):
    s = h.site(97.5, 23.141765, -82.356921)
    part = h.part
    box = s.box
    p = []
    # The four ranges round the patio (along 17 to 39, out 17 to 30), to the main cornice.
    p.append(part(box(0, 53.2, 0, 17), 0, 20.0))
    p.append(part(box(0, 53.2, 30, 40.3), 0, 20.0))
    p.append(part(box(0, 17, 17, 30), 0, 20.0))
    p.append(part(box(39, 53.2, 17, 30), 0, 20.0))
    # The attic storey, set back behind the balustrade.
    p.append(part(box(1.5, 51.7, 1.5, 15.5), 20.0, 23.5))
    p.append(part(box(1.5, 51.7, 31.5, 38.8), 20.0, 23.5))
    p.append(part(box(1.5, 15.5, 15.5, 31.5), 20.0, 23.5))
    p.append(part(box(40.5, 51.7, 15.5, 31.5), 20.0, 23.5))
    # The north front: the projecting centre to the cornice, and the arcaded loggia in front carrying the terrace.
    p.append(part(box(9.7, 42.4, -5.5, 0), 0, 20.0))
    p.append(part(box(11, 41, -5.5, 0), 20.0, 23.5))
    p.append(part(box(9.7, 42.4, -9.5, -5.5), 0, 8.5))
    # Turrets at the corners of the north front, with pinnacles.
    for a in (9.7, 38.4):
        p.append(part(box(a, a + 4, -5.5, -1.5), 0, 26.0))
        p.append(part(s.circle(a + 2, -3.5, 1.4, 12), 26.0, 30.0, 4.0, 'cone'))
    # The dome: square base, drum of paired columns, tiled dome, lantern.
    p.append(part(box(18, 36, -1, 15), 20.0, 26.0))
    p.append(part(s.circle(27, 7, 6.5), 26.0, 33.5))
    p.append(part(s.circle(27, 7, 6.2), 33.5, 38.5, 5.0, 'dome'))
    p.append(part(s.circle(27, 7, 1.6, 16), 38.0, 42.5, 1.0, 'dome'))
    # The ground it covers: OpenStreetMap's outline.
    o = s.ring([(-0.1, 40.2), (53.0, 40.4), (53.4, -1.3), (42.3, -0.7), (42.5, -9.4), (9.7, -9.5), (9.7, 0.1), (0.0, 0.0)])
    # Its mark: the tiled dome and lantern over the front of tall arched windows and the arcade.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##']
    # Seen from the Parque 13 de Marzo, looking south-south-west at the Refugio front.
    return {'o': [o], 'p': p, 'v': 187.5, 'g': mark}
