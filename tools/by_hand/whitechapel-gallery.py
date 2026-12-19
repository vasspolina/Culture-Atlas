"""Whitechapel Gallery, 77-82 Whitechapel High Street, London (Charles Harrison Townsend, 1898-1901; the Passmore Edwards
Library next door, Potts, Sulman & Hennings, 1891-92, joined to the gallery by Robbrecht en Daem with Witherford Watson
Mann, 2009).

From two street views of the frontage (Wikimedia Commons, "Whitechapel Gallery and Aldgate East station.jpg" and
"Whitechapel Art Gallery 2024-05-15.jpg"), a view from Commercial Road ("View of the Whitechapel Gallery from Commercial
Road - geograph.org.uk - 3962039.jpg"), Esri satellite imagery of the roofs, the Historic England listing text and
OpenStreetMap's outline (way 264131965, tagged Whitechapel Gallery), which fits the roofs and is kept as `o`.
The Townsend gallery is the western half: a buff terracotta front with the great arch set to the left, a band of small
windows, a projecting cornice, a set-back upper wall (now Rachel Whiteread's leaves) and two towers, the western one
wider and taller, each capped with a pair of small gables; behind it a long skylit hall under a raised lantern, its two
glazed strips plain on the satellite image. The red-brick library is the eastern half, with the Aldgate East entrance on
its ground floor, a Dutch gable, a small domed tower and a smaller gable, and a glass box on its roof from 2009.
Behind the library, and in a hipped wing to the west of the hall behind no. 83, are the 2009 galleries.

Published: the frontage plan (OpenStreetMap, 27.7 m along the street). Estimated: every height, scaled from the
photographs by the frontage widths (the gallery front taken as 15 m, the library as 12.7 m): the gallery cornice
11.3 m, upper wall 14.6 m, west tower 17.5 m (gables to 18.7), east tower 15.3 m (to 16.4); the library parapet
11.3 m, Dutch gable 15.9 m, dome 16 m; and the rear blocks and the west wing (10-12.5 m), which no photograph shows.
`along` runs east-north-east along the High Street from the gallery's west front corner; `out` runs towards the street
(the frontage is at out = 0, the lot runs back to out = -45).
"""


def draw(h):
    s = h.site(60.6, 51.515954, -0.070328)
    part = h.part
    p = []
    # The gallery front: the terracotta block to the cornice, the set-back upper wall, and the two towers.
    p.append(part(s.ring([(0, 0), (15, 0), (15, -6), (0.83, -6)]), 0, 11.3))
    p.append(part(s.box(4.3, 11.8, -6, -1.0), 11.3, 14.6))
    p.append(part(s.box(0.5, 4.3, -3.8, 0), 11.3, 17.5))
    p.append(part(s.box(0.5, 4.3, -3.8, -1.9), 17.5, 18.7, 1.2, 'gabled'))
    p.append(part(s.box(0.5, 4.3, -1.9, 0), 17.5, 18.7, 1.2, 'gabled'))
    p.append(part(s.box(11.8, 14.8, -3.0, 0), 11.3, 15.3))
    p.append(part(s.box(11.8, 14.8, -3.0, -1.5), 15.3, 16.4, 1.1, 'gabled'))
    p.append(part(s.box(11.8, 14.8, -1.5, 0), 15.3, 16.4, 1.1, 'gabled'))
    # The hall behind: a long slate roof, its ridge running back from the street, and the glazed lantern along it.
    p.append(part(s.ring([(0.83, -6), (2.2, -15.9), (2.5, -44.4), (11.7, -42.9), (11.5, -40), (15, -39.6), (15, -6)]), 0, 12.0))
    p.append(part(s.box(2.2, 15, -6, -40), 12.0, 15.5, 3.5, 'gabled'))
    p.append(part(s.box(5.6, 11.6, -9, -39), 14.0, 16.6, 1.4, 'gabled'))
    # The west wing behind no. 83: a hipped roof on the satellite image; and its low back corner.
    p.append(part(s.box(-5.0, 2.2, -16.5, -41.0), 0, 11.0, 3.0, 'hipped'))
    p.append(part(s.ring([(-3.8, -34.5), (-6.7, -35.3), (-6.4, -42.1), (-2.5, -41.6), (-2.0, -45.2), (2.5, -44.4), (2.2, -34.5)]), 0, 6.0))
    # The library front: three storeys to the parapet, the Dutch gable, the domed tower, the small gable, the glass box.
    p.append(part(s.ring([(15, 0), (27.7, 0), (28.6, -12.2), (15, -12.2)]), 0, 11.3))
    p.append(part(s.box(16.3, 21.0, -8.0, 0), 11.3, 15.9, 4.6, 'gabled'))
    p.append(part(s.box(21.0, 24.3, -3.6, -0.3), 11.3, 14.7))
    p.append(part(s.circle(22.65, -1.95, 1.6, 24), 14.7, 16.0, 1.3, 'dome'))
    p.append(part(s.box(24.2, 27.6, -5.0, 0), 11.3, 13.1, 1.8, 'gabled'))
    p.append(part(s.box(24.4, 27.8, -10.5, -5.0), 11.3, 14.1))
    # Behind the library: a flat-roofed block, then pitched roofs to the back of the lot.
    p.append(part(s.ring([(15, -12.2), (28.6, -12.2), (30.3, -25), (15, -25)]), 0, 10.0))
    p.append(part(s.ring([(15, -25), (30.3, -25), (31.9, -37.1), (15, -39.6)]), 0, 9.5))
    p.append(part(s.box(15, 30.5, -26, -37.5), 9.5, 12.5, 3.0, 'gabled'))
    return {
        'o': [h_outline(s)],
        'p': p,
        'v': 330.6,
        'g': [
            "#.#........",
            "###.....#.#",
            "###.....###",
            "###.....###",
            "###########",
            "#.#.#.#.###",
            "###########",
            "###...#####",
            "##.....####",
            "#.......###",
            "#.......###",
        ],
    }


def h_outline(s):
    # OpenStreetMap way 264131965, in this frame (along, out).
    return s.ring([(27.7, 0), (0, 0), (2.2, -15.9), (-5.3, -16.5), (-3.8, -34.5), (-6.7, -35.3), (-6.4, -42.1),
                   (-2.5, -41.6), (-2.0, -45.2), (11.7, -42.9), (11.5, -40.0), (31.9, -37.1), (28.6, -12.2)])
