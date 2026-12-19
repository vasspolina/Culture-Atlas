"""Contemporary Arts Center, Cincinnati: the Lois & Richard Rosenthal Center for Contemporary Art, 44 East Sixth
Street at the north-west corner of Sixth and Walnut (Zaha Hadid; competition 1998, built May 2001 to 2003, opened
31 May 2003; her first building in the United States). Seven storeys of galleries stacked like a puzzle of concrete
boxes and one long box clad in black metal, over a glazed lobby whose floor (the "urban carpet") curves up into the
back wall. The Sixth Street front is the "skin": bands of concrete, glass and black metal; the Walnut Street front is
the "sculpture": a relief of boxes that stand out over the pavement.

Sources: OpenStreetMap way 46129997 ("Rosenthal Center for Contemporary Art", wikidata Q127608708, 6 levels, height
40), kept as the outline: an L of 43.7 m on Sixth Street by 21.8 m on Walnut, with a back wing 13.5 m wide reaching
33.8 m deep at the west end. The JSON the atlas held also had a second part, a 36.7 m piece of the eight-storey office
building next door (way 1569533731); it is left out. The CAC's own page (seven storeys, 82,265 sq ft, the glass
lobby, the urban carpet rising up the north wall); English Wikipedia (footprint 11,000 sq ft, seven floors); ArchDaily
"AD Classics" (south front of glazing, concrete and black metal panel made of the long faces of the galleries; east
front a "topography of concrete faces"). Photographs: Wikimedia Commons "CenterForContemporaryArtPanorama.jpg" and
"CenterForContemporaryArtCorner.jpg" (from the south-east corner: lobby, a storey of concrete band, the two-storey
concrete corner box, a storey of glass, the long black box running the whole Sixth Street front and standing out
over Walnut at the corner, a long concrete beam over its west half, a strip of clerestory, the top concrete box
standing out over Walnut too), "Contemporary Arts Center, Cincinnati, 2019.jpg", "Contemp Art Center.JPG" and
"Contemporary Art Museum Cincinnati.JPG" (the Sixth Street front with a bus for scale); Bluffton University's pages
(front.jpg, side.jpg, sidedistant.jpg: Walnut Street from the north-east, the black box and a tall concrete box
standing out from the face, glazing at the north end); Esri World Imagery (the roof: a raised block with a slanting
west edge over the north-east, a glazed skylight along the back wall west of it, the back wing's roof lower, and the
roof standing about 2.5 m out over Walnut at the corner).

Published: the plan (OpenStreetMap, matching the 11,000 sq ft footprint) and the seven storeys. No height is
published; OpenStreetMap's 40 m is taken for the raised roof block. Estimates, scaled by a bus and by people at the
lobby: lobby 6.5 m; the concrete band to 12.5 m; the corner box to 18 m; the black box 18.5 to 26 m, its head at the
corner 18 to 28.5 m, standing 4.5 m out over Walnut; the concrete beam 22 to 28 m; the top box 28.5 to 36.5 m; the
raised block 40 m; the Walnut box 12.5 to 31 m, 2.5 m out; the back wing 31 m (lower in the aerial, height guessed).
How far each box stands out of the faces (0.4 to 1.5 m on Sixth Street) is estimated from the photographs.

`along` runs west-south-west (bearing 258.4) along the Sixth Street front from the corner of Walnut (39.102767,
-84.511826); `out` runs square to it, north-north-west into the block. Sixth Street is out 0, Walnut along 0; boxes
that stand out over the pavements have negative along (over Walnut) or negative out (over Sixth Street).
"""

CORNER = (39.102767, -84.511826)   # Sixth and Walnut, the outline's south-east corner
BEARING = 258.4

OUTLINE = [[-84.512392, 39.102987], [-84.512321, 39.102688], [-84.511826, 39.102767], [-84.511872, 39.10296],
           [-84.512214, 39.102911], [-84.512238, 39.10301], [-84.512392, 39.102987]]


def draw(h):
    s = h.site(BEARING, *CORNER)
    part = h.part
    p = []
    # The glazed lobby, set back a little under the floors above on both streets.
    p.append(part(s.ring([(1.5, 1.2), (43.65, 1.2), (43.0, 33.8), (29.4, 33.7), (29.6, 22.5), (1.1, 21.8)]), 0, 6.5))
    # The back wing to the north-west, behind the neighbours, lower in the aerial.
    p.append(part(s.ring([(29.6, 22.5), (43.23, 22.5), (43.0, 33.8), (29.4, 33.7)]), 6.5, 31.0))
    # The core of the front block, set back from both faces so the boxes stand out of it; the clerestory and the
    # glass storey read as its face.
    p.append(part(s.ring([(1.2, 1.2), (43.65, 1.2), (43.23, 22.5), (29.6, 22.5), (0.8, 21.8)]), 6.5, 28.5))
    # Sixth Street: the storey of concrete band with the name on it, west of the corner box.
    p.append(part(s.box(13.0, 43.7, 0.0, 4.0), 6.5, 12.5))
    # The two-storey concrete corner box, wrapping round onto Walnut.
    p.append(part(s.box(-1.2, 13.0, -0.6, 11.0), 6.5, 18.0))
    # The long black box: a band along the whole Sixth Street front ...
    p.append(part(s.box(16.0, 43.7, -0.8, 6.0), 18.5, 26.0))
    # ... and its head at the corner, deeper and taller, standing out over Walnut.
    p.append(part(s.box(-4.5, 16.0, -1.2, 12.0), 18.0, 28.5))
    # The long concrete beam laid over the west half of the black band.
    p.append(part(s.box(24.0, 43.7, -1.5, 4.0), 22.0, 28.0))
    # Walnut: the tall concrete box standing out of the face north of the black head.
    p.append(part(s.box(-2.5, 0.8, 12.0, 21.0), 12.5, 31.0))
    # The top concrete box over the whole front block, standing out over Walnut at the corner.
    p.append(part(s.ring([(-2.6, -0.4), (43.7, -0.4), (43.23, 22.5), (29.6, 22.5), (-0.4, 21.8)]), 28.5, 36.5))
    # The raised block over the north-east, its west edge slanting, as the aerial shows.
    p.append(part(s.ring([(20.0, 16.4), (-1.3, 17.1), (-2.0, 5.2), (15.0, 7.1)]), 36.5, 40.0))
    return {
        'o': [OUTLINE],
        'p': p,
        'v': 305,   # looking north-west from the corner of Sixth and Walnut: the Sixth Street skin and the Walnut relief
        'g': [
            '...........',
            '.#########.',
            '.#.......##',
            '.##########',
            '.##########',
            '.##########',
            '.#.....####',
            '.#.....#..#',
            '.#######..#',
            '.#.#.#.#.#.',
            '.#########.',
        ],
    }
