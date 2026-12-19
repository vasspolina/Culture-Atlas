"""Huntington Library, 1151 Oxford Road, San Marino (Myron Hunt with H. C. Chambers, 1919-20; Munger Research Center
joined on the north in 2004).

The record stands for the whole institution; the pin falls inside the Library building, which OpenStreetMap maps as
"Huntington Library" (relation 6940513, wikidata Q1400558) at one height, 16.8 m (Los Angeles County building data).
Its outline is right against Esri World Imagery and is kept as it is, Munger Research Center included. The massing is
read from that aerial view and from the photograph across the south garden ("Lightmatter huntington library.jpg",
Wikimedia Commons): a long two-storey south front, a colonnade of Ionic columns between two closed end bays, under a
low hipped tile roof; behind it flat-roofed stack blocks, an east-west hipped block and a north-south hipped wing, both
tiled; an east wing of flat roofs round a planted court, ending in a small hipped pavilion; the big flat Munger block to
the north. Plan positions are the mapped walls and the roof edges in the aerial view. Published: only the 16.8 m
top, taken here as the ridge of the tallest tiled block. Estimated from the photograph: cornice about 12 m, the other
ridges, the stack blocks (10 to 13 m), the east wing (6 to 7 m) and Munger (10 to 12 m).
`along` runs east (80.8 degrees) along the south front from its south-west corner; `out` runs south, so the building
lies at negative out, the front at out = 0, the colonnade stands 0.7 m proud of it.
"""


def draw(h):
    s = h.site(80.8, 34.12745, -118.112489)
    part = h.part
    p = []

    def hip(a0, a1, o0, o1, wall, top):
        p.append(part(s.box(a0, a1, o0, o1), 0, top, top - wall, 'hipped'))

    def flat(a0, a1, o0, o1, top, base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top))

    # The south front: one long block under a hipped tile roof, and the colonnade between the end bays.
    hip(0, 64.1, -13.3, 0, 12.0, 16.0)
    flat(7.2, 56.8, -0.2, 0.7, 11.6)
    flat(7.2, 56.8, -0.2, 0.9, 12.2, 11.6)
    # Behind it the stack blocks, flat, the eastern one the tallest.
    p.append(part(s.ring([(0, -13.3), (13, -13.3), (13, -45.2), (2.3, -45.2), (2.3, -20.1), (-1.4, -20.2), (-1.4, -14.7),
                          (-4.6, -14.6), (-4.6, -12.0), (0, -12.1)]), 0, 10.0))
    flat(13, 45, -46, -13.3, 11.0)
    flat(45, 57, -46, -13.3, 13.0)
    # The east-west hipped block, the tallest roof, with a flat link on its west.
    flat(9.8, 21, -62.2, -45.2, 10.0)
    hip(21, 57, -60, -46, 12.5, 16.8)
    # The north-south hipped wing.
    hip(32, 45.2, -98.3, -60, 12.0, 16.0)
    flat(32.2, 39.7, -101.1, -98.3, 8.0)
    # Low flat ranges west and east of that wing.
    flat(13.3, 32, -110, -62.2, 8.0)
    flat(45.2, 57.4, -100.8, -77.8, 4.5)
    flat(35.3, 50.7, -111.2, -98.3, 8.0)
    # The east wing round its court: a thin south range, a deeper north range, the east range and its hipped pavilion.
    flat(57, 101.1, -19.2, -13.3, 6.0)
    flat(61.6, 108, -59.4, -36.7, 7.0)
    flat(94, 108, -51.5, -13.3, 7.0)
    hip(98, 110.9, -46, -24, 8.0, 12.0)
    # Munger Research Center: a big flat block to the north, its north half a little higher.
    p.append(part(s.ring([(57.4, -73.3), (86.8, -73.3), (86.8, -87.6), (86.4, -96.1), (91.0, -96.1), (91.0, -118.2),
                          (86.4, -118.2), (86.5, -128.4), (87.0, -128.4), (87.0, -141.0), (25.8, -141.0), (25.8, -111.2),
                          (57.4, -111.2)]), 0, 10.0))
    flat(25.8, 87.0, -141.0, -111.2, 12.0, 10.0)

    # The ground it covers, as OpenStreetMap outlines it (relation 6940513): the outer wall and its two courts.
    o = [
        [[-118.11178, 34.128713], [-118.111786, 34.128712], [-118.111768, 34.128623], [-118.111719, 34.128629],
         [-118.111681, 34.128433], [-118.11173, 34.128426], [-118.111687, 34.128225], [-118.111787, 34.128211],
         [-118.11179, 34.128222], [-118.111912, 34.128206], [-118.111885, 34.128071], [-118.111619, 34.128107],
         [-118.111605, 34.128037], [-118.111422, 34.128062], [-118.111412, 34.128013], [-118.111381, 34.128017],
         [-118.111343, 34.127822], [-118.111374, 34.127817], [-118.111355, 34.127723], [-118.111369, 34.127721],
         [-118.111367, 34.127706], [-118.111426, 34.127698], [-118.111429, 34.127712], [-118.111825, 34.12766],
         [-118.111802, 34.127541], [-118.11188, 34.12753], [-118.111879, 34.127524], [-118.112368, 34.12746],
         [-118.11241, 34.127454], [-118.112412, 34.12746], [-118.112489, 34.12745], [-118.11251, 34.127557],
         [-118.112559, 34.12755], [-118.112564, 34.127573], [-118.112529, 34.127578], [-118.112539, 34.127627],
         [-118.112499, 34.127632], [-118.112543, 34.127854], [-118.112462, 34.127865], [-118.11248, 34.127954],
         [-118.112447, 34.127958], [-118.112459, 34.12802], [-118.112455, 34.12802], [-118.112517, 34.12834],
         [-118.112314, 34.128367], [-118.112319, 34.128393], [-118.112239, 34.128404], [-118.112234, 34.128379],
         [-118.112175, 34.128387], [-118.112139, 34.128205], [-118.112009, 34.128222], [-118.112049, 34.128426],
         [-118.112121, 34.128416], [-118.112139, 34.128509], [-118.112304, 34.128487], [-118.112302, 34.128476],
         [-118.112403, 34.128462], [-118.112457, 34.128737], [-118.112355, 34.128751], [-118.112354, 34.128747],
         [-118.111904, 34.128808], [-118.111905, 34.128812], [-118.111802, 34.128826], [-118.11178, 34.128713]],
        [[-118.112107, 34.12818], [-118.111958, 34.128199], [-118.111932, 34.128065], [-118.11198, 34.128059],
         [-118.111981, 34.128065], [-118.111988, 34.128065], [-118.111991, 34.128078], [-118.112085, 34.128065],
         [-118.112107, 34.12818]],
        [[-118.111871, 34.127866], [-118.111878, 34.127902], [-118.111949, 34.127892], [-118.111912, 34.127702],
         [-118.111516, 34.127755], [-118.111546, 34.12791], [-118.111871, 34.127866]],
    ]
    # Its mark: the south front, the hipped roof over the colonnade between the closed end bays.
    mark = ['...........',
            '..#######..',
            '.#########.',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from the south garden and its fountain, looking north at the colonnade.
    return {'o': o, 'p': p, 'v': 351, 'g': mark}
