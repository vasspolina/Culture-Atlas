"""Ogden Museum of Southern Art, 925 Camp Street, New Orleans: two buildings on the west side of Camp Street, with
the Confederate Memorial Hall (a separate museum, not drawn here) standing between them.

Stephen Goldring Hall (Errol Barron and Michael Toups, opened 2003): a five-storey block of stone, red render and glass
block (47,000 sq ft, Wikipedia). From Camp Street: a tall red block at the north end that comes forward to the
pavement, a narrow glass-block tower beside it, and the recessed entrance bay (stone portico under a wall of glass
block) on a forecourt beside the Memorial Hall; lower red slabs behind.
Patrick F. Taylor Library, built 1887-89 as the Howard Memorial Library (H. H. Richardson's design, completed by
Shepley, Rutan and Coolidge): a long, low brownstone hall under a steep red tile roof, a round reading room at the west
end (inside diameter 41 ft 4 in, Ogden Museum), a gabled entrance pavilion with a small polygonal tower on the south
front (Andrew Higgins Drive), the book room (75 by 40 ft) to the east, and round turrets at the two Camp Street corners.

Sources: the OpenStreetMap ways 427521132 (Goldring Hall) and 1391223539/-36/-37 (the library and its turrets; way
1391223540 and the turret 1391223538 are the Memorial Hall and are left out); Wikimedia Commons "Ogden Museum of
Southern Art (55151866298).jpg" (Camp Street front from the north-east) and "Ogden Entrance.jpg" (the entrance bay);
the Ogden Museum's photograph of the library from the south-west (ogdenmuseum.org, Library19.jpg); Esri World Imagery
over the OpenStreetMap ways (the outlines fit; Goldring Hall's roof leans some 13 m north, so it stands near 27 m).
Published: five storeys, the reading room and book room sizes. Estimated from the photographs (van and people for
scale): Goldring's red north block 27 m, the glass-block tower 23.5 m, the rest 21 m, the entrance bay 18.5 m; the
library's walls 7 m, main ridge 14 m, the reading room's roof 13 m, the entrance tower 15 m, the turrets 11 m.
The gray roofed strip between the library and the Memorial Hall in the imagery is left out: whose it is is unclear.

`along` runs north-north-east (bearing 15) up Camp Street from the record's pin, which is on Goldring Hall; `out` runs
square to it, east-south-east towards Camp Street (the street fronts are at out 7 to 17).
"""

GOLDRING = [(-7.0, -21.7), (20.0, -21.9), (20.4, 16.7), (7.8, 16.8), (7.7, 13.9), (4.3, 13.9), (4.3, 10.6),
            (3.4, 10.6), (3.4, 6.9), (-6.8, 7.0)]
# the library hall without its round west end; its south front at along -37.7, north at -26
LIBRARY = [(-19.5, -3.7), (-26.2, -3.5), (-26.4, -12.4), (-25.5, -12.5), (-25.7, -19.5), (-26.6, -19.5),
           (-26.9, -27.1), (-25.7, -27.2), (-25.6, -28.5), (-25.8, -29.7), (-26.4, -31.3), (-27.6, -32.8),
           (-29.2, -33.9), (-30.6, -34.4), (-32.2, -34.5), (-33.6, -34.2), (-35.6, -33.3), (-37.0, -31.7),
           (-37.8, -30.1), (-38.1, -28.5), (-38.0, -27.1), (-37.8, -21.1), (-40.2, -21.1), (-41.2, -20.0),
           (-41.1, -17.7), (-39.9, -16.6), (-37.7, -16.7), (-37.7, -14.5), (-37.1, 6.7), (-37.0, 9.0),
           (-35.7, 9.0), (-27.3, 8.8), (-25.9, 8.2), (-25.9, 6.6), (-26.1, 0.0), (-19.4, -0.2)]


def draw(h):
    s = h.site(15)
    part = h.part
    g_ring = s.ring(GOLDRING)
    l_ring = s.ring(LIBRARY)
    p = [
        # Stephen Goldring Hall
        part(s.ring([(-7.0, -21.7), (7.8, -21.8), (7.8, -0.0), (-4.5, 0.0), (-4.5, 7.0), (-6.8, 7.0)]), 0, 21.0),
        part(s.box(-4.5, 3.4, 0.0, 7.0), 0, 18.5),                # the entrance bay, glass block over the portico
        part(s.box(3.4, 7.8, 0.0, 6.9), 0, 21.0),
        part(s.ring([(3.4, 6.9), (7.8, 6.9), (7.7, 13.9), (4.3, 13.9), (4.3, 10.6), (3.4, 10.6)]), 0, 23.5),
        part(s.ring([(7.8, -21.8), (20.0, -21.9), (20.4, 16.7), (7.8, 16.8)]), 0, 27.0),
        part(s.box(-2.0, 5.0, -11.0, -2.0), 21.0, 22.6),          # the atrium skylight
        part(s.box(12.0, 18.0, -8.0, 2.0), 27.0, 29.0),           # roof plant
        # Patrick F. Taylor Library
        part(l_ring, 0, 7.0),
        part(s.box(-37.7, -26.0, -22.0, 7.5), 7.0, 14.0, 7.0, 'hipped'),
        part(s.circle(-31.9, -28.2, 6.3), 0, 13.0, 6.0, 'cone'),
        part(s.box(-39.0, -29.0, -18.5, -10.5), 7.0, 14.0, 7.0, 'gabled'),   # the entrance pavilion's gable
        part(s.circle(-39.2, -18.9, 2.3, 8), 0, 15.0, 5.0, 'pyramidal'),       # the entrance tower
        part(s.box(-26.1, -19.4, -3.7, -0.1), 0, 9.0, 3.0, 'gabled'),           # north wing
        part(s.circle(-25.3, 8.5, 1.95, 16), 0, 11.0, 3.0, 'cone'),
        part(s.circle(-37.3, 8.5, 1.95, 16), 0, 11.0, 3.0, 'cone'),
    ]
    g = [
        '......#####',
        '......#####',
        '..###.#####',
        '..###.#####',
        '..#####.#.#',
        '..#########',
        '#.##.#.##.#',
        '###.....#.#',
        '###.#.#.#.#',
        '###.#.#.#.#',
        '###########',
    ]
    return {'o': [g_ring, l_ring], 'p': p, 'v': 270, 'g': g}
