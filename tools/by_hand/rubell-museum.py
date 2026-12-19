"""Rubell Museum, 1100 NW 23rd Street, Allapattah, Miami (Selldorf Architects, opened December 2019): six one-storey
former produce and rice warehouses (one of them a small house) on the south side of NW 23rd Street, joined into one
museum of 40 galleries. A planted courtyard garden in the old loading yard opens to the street and is the way in,
with covered walkways round it to the reception, the restaurant (east side) and an internal street leading to the
galleries (west side). The walls are grey-painted stucco with a few inserted windows. This is the Miami building;
the Washington DC branch (the former Randall Junior High School) is not drawn.

Sources: OpenStreetMap way 435847255 ("Rubell Museum", wikidata Q86757788, height 11.8 from the Miami-Dade building
data), kept as the outline; the Wikidata point (25.79866, -80.21484) lies inside it, as does the record's pin.
Esri World Imagery (zoom 19) over the outline: the white roofs of the separate blocks, their seams and the short
shadows they cast north-west (the middle blocks a little higher than the west block, the main east block higher
than its northern extension, the walkway strips lowest), the garden in the north notch, the planted gap on the
south side, the open court with a metal frame in the north-west notch. Selldorf Architects' news page (six
structures, single-storey, about 100,000 sq ft, courtyard garden in place of the loading dock, internal street);
Architectural Record (76,000 sq ft, six structures including a small house, a full block, galleries west and
restaurant east, partition walls up to 20 ft); Wallpaper* photographs by Nicholas Venezia: the long grey street wall
with tall windows, the gated gap with a flat canopy on posts between two blocks, the garden behind its fence with a
lower block and its projecting canopy beside it, the covered walkway round the garden.

Published: the plan (the mapped outline, which the aerial matches block for block). No height is published.
Estimates: middle (gallery) blocks 8.5 m, scaled from a window of about 2.7 m in the street-wall photograph and
consistent with 20 ft partitions inside; west block 7.5 m and the main east block 7.5 m (lower by their shadows);
the east block's northern extension on the garden 5.5 m; the small house 4.5 m; covered walkways 4 m. The 11.8 m
in OpenStreetMap reads as the top of the rooftop plant, which is not drawn.

`along` runs east (bearing 88.2) with the NW 23rd Street front from the record's pin; `out` runs square to it, to
the south. The street front lies at out -26 to -23, the south front (the car park by the railway) at out 21; the
west end (NW 12th Avenue) at along -92.5, the east end at along 93; the garden fills along 16 to 50, out -26 to -3.
"""

OUTLINE = [
    [-80.2133812, 25.7989446], [-80.2133773, 25.7988333], [-80.2133362, 25.7988345], [-80.2133259, 25.7985427],
    [-80.2137488, 25.7985305], [-80.2137535, 25.7986641], [-80.2138692, 25.7986608], [-80.2138643, 25.7985233],
    [-80.2146876, 25.7984995], [-80.2146873, 25.7984913], [-80.214817, 25.7984875], [-80.2149254, 25.7984488],
    [-80.2151378, 25.7984427], [-80.2151758, 25.7984733], [-80.2151876, 25.7988075], [-80.2150464, 25.7989113],
    [-80.2148082, 25.7989182], [-80.2148025, 25.7987581], [-80.2147012, 25.798761], [-80.2147069, 25.7989214],
    [-80.2144599, 25.7989286], [-80.2144591, 25.7989051], [-80.2141111, 25.7989159], [-80.2141013, 25.7987278],
    [-80.2137583, 25.7987398], [-80.2137612, 25.7988214], [-80.2137153, 25.7988227], [-80.2137187, 25.7989207],
    [-80.2136266, 25.7989233], [-80.213627, 25.7989375], [-80.2133812, 25.7989446]]


def draw(h):
    s = h.site(88.2, 25.7987, -80.21426)
    part = h.part
    p = []

    # West block, with its cut corners on NW 12th Avenue and the open court (metal frame) in its north-east notch.
    p.append(part(s.ring([(-92.5, -14.9), (-78.0, -26.0), (-54.2, -26.0), (-54.1, -8.2), (-44.0, -8.2),
                          (-44.0, 21.9), (-56.5, 21.9), (-67.5, 25.9), (-88.8, 25.9), (-92.5, 22.3)]), 0, 7.5))
    # The three gallery warehouses in the middle; the third turns south-east behind the garden walkway.
    p.append(part(s.ring([(-44.0, -26.0), (-19.2, -26.1), (-19.2, 21.0), (-44.0, 21.9)]), 0, 8.5))
    p.append(part(s.box(-19.2, -6.9, -23.5, 21.0), 0, 8.5))
    p.append(part(s.ring([(-6.9, -23.5), (15.7, -23.6), (16.0, 3.5), (30.4, 3.5), (30.4, 21.0), (-6.9, 21.0)]), 0, 8.5))
    # The small house beside it, on the south front.
    p.append(part(s.box(30.4, 39.0, 3.5, 8.4), 0, 4.5))
    p.append(part(s.box(30.4, 39.0, 8.4, 21.0), 0, 4.5))
    # Covered walkways: along the garden's south side (over to the gated south gap) and up its east side.
    p.append(part(s.box(16.0, 50.4, -2.8, 3.5), 0, 4.0))
    p.append(part(s.box(39.0, 50.6, 3.5, 5.6), 0, 4.0))
    p.append(part(s.box(43.0, 50.4, -20.6, -2.8), 0, 4.0))
    p.append(part(s.box(37.7, 43.0, -21.0, -12.0), 0, 4.0))
    # East block (restaurant and multipurpose rooms) and its lower extension on the garden, to the street.
    p.append(part(s.ring([(50.4, -11.9), (55.0, -11.9), (55.0, -15.6), (88.9, -15.6), (88.9, -12.1), (93.0, -12.1),
                          (93.0, 20.4), (50.6, 20.5), (50.6, 5.6), (50.4, 5.6)]), 0, 7.5))
    p.append(part(s.ring([(55.0, -15.6), (55.0, -22.9), (64.2, -22.9), (64.2, -24.4), (88.9, -24.4), (88.9, -15.6)]), 0, 5.5))

    g = ['...........',
         '...........',
         '......###..',
         '.....#####.',
         '######.#...',
         '######.#...',
         '######.####',
         '######.#..#',
         '######.#..#',
         '###########']
    return {'o': [OUTLINE], 'p': p, 'v': 178, 'g': g}
