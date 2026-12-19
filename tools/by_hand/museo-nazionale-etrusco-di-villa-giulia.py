"""Museo Nazionale Etrusco di Villa Giulia, Piazzale di Villa Giulia 9, Rome (Vignola, Vasari and Ammannati for Julius III,
1551-1555; museum since 1889; the two outer wings 1930s).

There is no mapped file for this record. The footprint is OpenStreetMap's multipolygon "Villa Giulia" (relation 15322665,
its two outer rings: the villa with its wings, and the nymphaeum block), which matches Esri satellite imagery within a few
metres. The massing is from the photographs on Wikimedia Commons: the front from Viale delle Belle Arti ("Villa Giulia
(Roma) 1.jpg", "Museo Etrusco Villa Giulia facade.jpg"), the hemicycle from the first courtyard ("Museo nazionale etrusco
di Villa Giulia Panorama.jpg", "... L'emiciclo e il primo cortile.jpg"), Ammannati's loggia ("Villa Giulia - loggia
ammannati dal primo cortile 1040219.JPG") and the nymphaeum ("La loggia et le nymphée de la Villa Giulia (Rome)
(5885291089).jpg"), with Italian Wikipedia's description: a straight two-storey front, a semicircular back on the first
courtyard, Ammannati's loggia, the sunken nymphaeum in three levels, a third garden, and two outer wings added in the 1930s.
No height is published: all heights are estimated from the photographs (people and cars for scale): the casino's cornice
about 17 m under a low hipped roof, the hemicycle's eaves about 15.5 m with square pavilions at its ends, the loggia about
12.5 m, the nymphaeum's upper walls about 8 m above the garden, the 1930s wings one tall storey, about 9 m.
`along` runs up the front, from its south-west corner towards Viale delle Belle Arti (bearing 30); `out` runs from the
front into the villa along its axis (bearing 120). The front is at out = -34.6; the hemicycle's middle is at along -3.8,
out -5; the pin (the museum's node) stands in the first courtyard just in front of it.
"""

OUTER = [(-16.8, -4.9), (-16.8, 1.1), (-25.7, 1.1), (-25.7, 0.2), (-44.4, 0.1), (-44.4, 73.5), (-17.1, 73.6), (-17.1, 81.5),
         (-53.2, 81.5), (-53.2, -11.8), (-26.8, -11.8), (-26.8, -23.2), (-21.1, -23.2), (-21.1, -34.6), (13.9, -34.6),
         (13.9, -23.2), (19.2, -23.2), (19.2, -6.6), (34.7, -6.6), (34.7, -11.4), (42.3, -11.4), (41.2, 82.2), (7.5, 81.7),
         (7.7, 73.9), (33.7, 74.2), (34.6, 0.0), (17.7, 0.0), (17.8, 1.3), (9.2, 1.3), (9.2, -4.9), (9.0, -8.5), (7.7, -11.8),
         (5.7, -14.8), (2.9, -17.0), (-0.4, -18.4), (-4.1, -18.8), (-7.5, -18.3), (-10.7, -16.8), (-13.4, -14.6),
         (-15.4, -11.7), (-16.6, -8.4)]
NYMPHAEUM = [(8.7, 57.8), (-18.0, 57.5), (-17.7, 30.1), (9.0, 30.4)]


def draw(h):
    s = h.site(30, 41.91823, 12.4781)
    part = h.part
    p = []
    # The casino: the straight two-storey front, seven bays, under a low hipped roof; the clock attic at its back.
    p.append(part(s.box(-21.1, 13.9, -34.6, -23.2), 0, 20.5, 3.5, 'hipped'))
    p.append(part(s.box(-9.0, 1.4, -25.5, -21.5), 17.0, 20.0))
    # The hemicycle: two storeys bent round the first courtyard (portico below), with a square pavilion at each end.
    ha, ho = -3.8, -5.0
    p.append(part(s.arc(ha, ho, 13.2, 22.5, 180, 360, 30), 0, 15.5))
    p.append(part(s.arc(ha, ho, 14.5, 21.2, 180, 360, 30), 15.5, 17.0))
    p.append(part(s.box(-26.8, -16.8, -23.2, -4.9), 0, 18.5, 1.5, 'hipped'))
    p.append(part(s.box(9.2, 19.2, -23.2, -4.9), 0, 18.5, 1.5, 'hipped'))
    # The low porticos and ranges that run on from the pavilions to the outer wings.
    p.append(part(s.box(-53.2, -26.8, -11.8, 0.1), 0, 9.0))
    p.append(part(s.box(-26.8, -16.8, -4.9, 1.1), 0, 8.0))
    p.append(part(s.box(19.2, 34.7, -6.6, 0.0), 0, 9.0))
    p.append(part(s.box(9.2, 19.2, -4.9, 1.3), 0, 8.0))
    # The screen walls with niches that close the first courtyard on both sides, up to Ammannati's loggia.
    p.append(part(s.box(-18.0, -16.6, 1.1, 30.1), 0, 8.0))
    p.append(part(s.box(7.6, 9.0, 1.3, 30.4), 0, 8.0))
    # The nymphaeum block: Ammannati's loggia across the axis, the walls round the sunken court, the rear loggia with its arch.
    p.append(part(s.box(-17.7, 9.0, 30.2, 36.5), 0, 12.5))
    p.append(part(s.box(-17.8, -13.0, 36.5, 51.5), 0, 8.0))
    p.append(part(s.box(4.2, 8.9, 36.5, 51.5), 0, 8.0))
    p.append(part(s.box(-18.0, 8.7, 51.5, 57.7), 0, 8.0))
    p.append(part(s.box(-7.5, -1.5, 51.5, 57.7), 8.0, 10.5))
    # The 1930s museum wings along both sides of the gardens, each turning in at the far end.
    p.append(part(s.box(-53.2, -44.4, -11.8, 81.5), 0, 9.0))
    p.append(part(s.box(-44.4, -17.1, 73.6, 81.5), 0, 9.0))
    p.append(part(s.ring([(34.7, -11.4), (42.3, -11.4), (41.2, 82.2), (33.7, 82.0), (34.6, 0.0)]), 0, 9.5))
    p.append(part(s.box(7.6, 33.7, 73.9, 81.9), 0, 9.5))
    # The ground the complex covers, as OpenStreetMap outlines it.
    o = [s.ring(OUTER), s.ring(NYMPHAEUM)]
    # Its mark: Vignola's front, two storeys of windows, the arched portal in the middle, chimneys on the roof.
    mark = ['...#...#...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
            '#.##...##.#',
            '###########']
    # Seen from the piazzale, as in the photographs: the camera looks along the axis, east-south-east, at the front.
    return {'o': o, 'p': p, 'v': 120, 'g': mark}
