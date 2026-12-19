"""Centre Pompidou Hanwha, the annex of the 63 Building, 50 63-ro, Yeouido, Seoul (Wilmotte & Associés, construction
supervision Gansam Architects & Partners; opening ceremony 19 May 2026, open to the public from 4 June 2026).

The museum fills the low annex at the foot of the 63 Building (1985), which earlier held the 63 SeaWorld aquarium.
Wilmotte rebuilt it as a "box of light": a ground floor of glass and concrete, then a band of upright translucent glass
panels, curved like Korean roof tiles, running the whole street front. At the south-east end a taller box rises behind
the band, wrapped in the same panels. It holds the two double-height galleries. The 63 Building tower stands against
the annex's back wall and is not drawn: it is a separate building (way 64989671, 249 m) and is not the museum.

Sources: OpenStreetMap way 385228664 (the annex) and its parts 463613650 (the long block), 463613651 (a wedge between
the block and the tower's foot) and 463613652 (a half drum on that wedge), all at 15 m. The outline is taken from them
as mapped; the pin lies inside the long block. Photographs seen: Wilmotte's project photographs (nos. 19, 20 and 30:
square-on to the street front by day and at dusk, and along it from the north-west corner), the Dezeen lead image and
designboom nos. 01, 03 and 10. Published: four levels, more than 11,000 m² (Centre Pompidou), a 150 m glass front
(Wilmotte; the mapped block is 147.6 m), two double-height galleries of 1,650 m² each (Dezeen). Estimated: the band's
top at 15 m (the mapped height; the square-on photograph scaled from the tower's 44 m end face gives 15 to 16 m), the
ground floor's 4.5 m under the band, the tall box's top at 31 m (about twice the band in the view along the front)
and where it starts: about 40 m from the south-east end, as in the square-on views. Its footprint (about 43 by 29 m,
some 1,260 m²) is smaller than one gallery's published area; the galleries may run behind the tower's foot, which no
photograph shows, so the box is kept inside the mapped block. The Esri aerial here leans too far to read the roofs.

Frame: h.site(141.5) at the block's west corner (on 63-ro): `along` runs south-east along the street front, `out`
runs square to it, south-west; the block lies at out -29.4 to 0, so out 0 is the street front. In metres.
"""

LAT, LON = 37.5200313, 126.9390892   # west corner of the block (OpenStreetMap node of way 463613650)
L, D = 147.6, 29.4                   # the block: length along 63-ro, depth back to the tower
BAND, GROUND, TALL = 15, 4.5, 31
TALL_FROM = 105                      # where the tall box starts, along

# Wedge between the block and the tower's foot, and the half drum on it (ways 463613651, 463613652), as (along, out).
WEDGE = [(59.7, -29.2), (96.0, -28.9), (96.1, -37.6), (83.3, -37.6), (83.3, -35.8), (82.8, -35.2), (77.0, -35.3),
         (76.4, -36.0), (76.4, -37.6), (59.7, -37.8)]
DRUM = [(96.0, -31.0), (96.8, -31.0), (97.4, -31.2), (98.1, -31.5), (98.7, -32.1), (99.0, -32.8), (99.2, -33.5),
        (99.1, -34.3), (98.8, -35.0), (98.5, -35.5), (98.0, -35.9), (97.5, -36.2), (96.8, -36.3), (96.1, -36.3)]


def draw(h):
    s = h.site(141.5, LAT, LON)
    part = h.part
    p = [
        # The low block behind its ground floor, which stands 1.5 m back under the glass band.
        part(s.box(0, L, -D, -1.5), 0, BAND),
        # The glass band along the street front, over the ground floor.
        part(s.box(0, TALL_FROM, -1.5, 0), GROUND, BAND),
        # The tall box of the galleries at the south-east end, its panels coming down to the pavement.
        part(s.box(TALL_FROM, L, -D, 0), 0, TALL),
        # Wedge and half drum at the tower's foot.
        part(s.ring(WEDGE), 0, BAND),
        part(s.ring(DRUM), 0, BAND),
    ]
    o = [s.box(0, L, -D, 0), s.ring(WEDGE), s.ring(DRUM)]
    # Its mark: the long low band of upright panels over a recessed ground floor, the gallery box rising at the end.
    mark = ['.......####',
            '.......####',
            '.......####',
            '###########',
            '#.#.#.#.###',
            '###########',
            '.#########.']
    # Seen from 63-ro, across the street front (which faces south-west), a little from the north-west corner.
    return {'o': o, 'p': p, 'v': 65, 'g': mark}
