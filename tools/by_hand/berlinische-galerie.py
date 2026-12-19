"""Berlinische Galerie, Alte Jakobstraße 124-128, Kreuzberg (glass warehouse of the Senate reserve, 1965; converted to the
museum by Jörg Fricke, opened 22 October 2004).

From photographs of the entrance across the yellow letter field (Wikimedia Commons: "Berlinische Galerie, Außenansicht.jpg",
"2012-08 Berlinische Galerie anagoria.JPG", "Berlinische Galerie aussen.JPG", "Berlinische Galerie 2024.jpg",
"Berlinische Galerie und Berlin-Kreuzberg.jpg"), Esri aerial imagery, and OpenStreetMap's footprint and parts (way
33743630 and its building:parts), which the aerial confirms. Published: the hall's floor area (4600 m²) and its inner
height (11 m, German Wikipedia). Estimated from the photographs, scaled by the doors and the storeys: the glazed entrance
box about 5.5 m, the white tower behind it about 12.8 m, the two-storey wing 6.5 m with a louvred plant room on it, the
hall's walls about 10 m with a raised middle to 11.5 m (the aerial shows the middle of the roof built up), the grey
four-storey office wing with the café about 13.5 m.

The museum is a square hall about 59 m a side, entered from the south, where the letter field runs along the front from
Alte Jakobstraße; the offices stand along the east side. `along` runs with the south front, east-south-east (bearing
113.6), from the pin; `out` runs square to it, positive towards the forecourt (south-south-west). The hall's south wall is
at out = 26, the front of the wing at 36.8, the front of the tower and the entrance box at 41.6.
"""

# OpenStreetMap's outline of the whole building (way 33743630), [lon, lat].
OUTLINE = [[13.39793, 52.504319], [13.398733, 52.504105], [13.398671, 52.504019], [13.398729, 52.504003],
           [13.398736, 52.504015], [13.398876, 52.503989], [13.3988, 52.503857], [13.398756, 52.503867],
           [13.398648, 52.503722], [13.398696, 52.503709], [13.398707, 52.503703], [13.398708, 52.503696],
           [13.398694, 52.503675], [13.398687, 52.503676], [13.398599, 52.503552], [13.398616, 52.503547],
           [13.398586, 52.503503], [13.398345, 52.503566], [13.398286, 52.503484], [13.398098, 52.503534],
           [13.398127, 52.503574], [13.397583, 52.503718], [13.397645, 52.503804], [13.397578, 52.503821],
           [13.397665, 52.503946], [13.397637, 52.503954], [13.397829, 52.504223], [13.397856, 52.504216],
           [13.39793, 52.504319]]


def draw(h):
    s = h.site(113.6, 52.503906, 13.398233)
    part = h.part
    p = []
    # The hall: the old glass warehouse, a square of about 59 m, its walls about 10 m.
    p.append(part(s.ring([(-37.2, -34.0), (22.2, -33.9), (22.1, 26.1), (-36.9, 26.4)]), 0, 10.0))
    # The middle of its roof, built up with the raised plant and roof lights the aerial shows.
    p.append(part(s.box(-26, 12, -24, 16), 10.0, 11.5))
    # A low strip along the west wall.
    p.append(part(s.box(-39.2, -37.0, -21.4, 11.3), 0, 4.0))
    # The two-storey wing along the forecourt, glazed below, and the louvred plant room on its east end.
    p.append(part(s.box(-32.0, 8.2, 26.2, 36.8), 0, 6.5))
    p.append(part(s.box(-12.0, 8.2, 26.2, 31.5), 6.5, 9.5))
    # The white tower beside the entrance: a slab about 5 m wide whose broad side faces east over the entrance box.
    p.append(part(s.box(8.2, 13.4, 27.0, 41.6), 0, 12.8))
    # The glazed entrance box with its white band, standing forward of the hall.
    p.append(part(s.box(13.4, 22.1, 26.1, 41.6), 0, 5.5))
    # The grey office wing on the east side, with the café on the forecourt: four storeys, three in the middle.
    p.append(part(s.ring([(22.0, 16.3), (22.1, 31.6), (39.8, 31.5), (39.8, 26.2), (38.5, 26.2), (38.4, 11.1),
                          (27.1, 11.2), (27.1, 16.3)]), 0, 13.5))
    p.append(part(s.ring([(22.1, -15.6), (22.0, 16.3), (27.1, 16.3), (27.1, 11.2), (38.9, 11.1), (38.9, 7.5),
                          (34.0, 7.5), (34.2, -10.2), (31.2, -9.8), (30.6, -15.9)]), 0, 9.6))
    p.append(part(s.ring([(22.2, -23.4), (22.1, -15.6), (30.6, -15.9), (31.2, -9.8), (37.4, -10.4), (36.2, -25.9),
                          (26.3, -24.8), (26.5, -23.4)]), 0, 13.0))
    # Its mark: the entrance as seen across the letter field, the tower behind the glazed box, the wing to the left.
    mark = ['..###......',
            '..###......',
            '..###......',
            '..#######..',
            '..#######..',
            '..#########',
            '###.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the south-east end of the letter field, as in the photographs: the camera looks north-north-west.
    return {'o': [OUTLINE], 'p': p, 'v': 340, 'g': mark}
