"""Art Gallery of Western Australia, Perth: the Main Gallery Building in the Perth Cultural Centre (Charles Sierakowski
of the Public Works Department, opened 2 October 1979; late Brutalist, clad in sand-coloured concrete block, re-clad
like for like in 2012), with the rooftop 'Elevate' (TAG Architects with fjmt, now fjcstudio; ADCO, opened November 2021).

The building is a cluster of hexagonal halls on a 60-degree grid. A lower ring of galleries, about 14.5 m to its
parapet, wraps a taller central block of hexagonal halls; since 2021 the ring's roof is a public deck (timber, with
two terraces paved in triangles at the north-east and south-east), with a one-storey bronze-clad, glazed bar pavilion
against the central block, a screen by Christopher Pease (34 m long, 5 m tall) on the central block's walls, and a
sharp, bronze-clad external lift at the north tip, standing off the building and joined to the deck by a sky bridge.
Hexagonal stair towers with dome skylights stand out at the west, north and east tips. The heritage Centenary Galleries
(the former Police Courts, north-east) and the Administration Building (south-east) stand apart, with trees between,
and are not drawn.

Sources: OpenStreetMap's outline of the Main Gallery Building (way 30736563, part of relation 11133606, 'Art Gallery of
Western Australia Complex'), which fits the Google aerial view (about 0.13 m a pixel, taken after 2021); the glazed
space-frame awning at the west entrance (way 1573614228, building=roof; the inHerit record names the space-frame
awning); fjcstudio's project page and photographs (the plaza facade from the north-west with the lift at its left,
the lift and sky bridge, the south-east terrace with the screen), ADCO's case study and photographs (the deck, the
pavilion against the central block, the screen), the State Government's 2021 media statement. Published: dates,
architects, the screen's size, 'five storeys' (inHerit). Estimated from the photographs (people for scale) and the
aerial view: the ring at 14.5 m, the central block at 23.5 m (its eastern plant hall 22 m), the bar pavilion 4.5 m
over the deck (19 m), the stair towers 17.5 m, the lift 21.5 m to the top of its sloped head, the sky bridge at deck
level, the awning 4.5 to 5.5 m. The central block, pavilion, towers and lift are traced from the aerial view.

`along` runs north-east (bearing 58) along the plaza facade, from its west corner (along = 0, the first node of the
outline) to the north tip (along = 22); `out` runs south-east, square to it, into the building. The lift stands about
8 m off the north-east face, at along = 33.5, out = 3.6, with the bridge running south from it to the deck.
The camera opens looking south-east at the plaza facade, as the photographs show it, with the lift at its left.
"""

# OpenStreetMap's outline of the Main Gallery Building (way 30736563), [lon, lat].
OUTLINE = [[115.8605995, -31.9504143], [115.8607973, -31.9503103], [115.860999, -31.9504059], [115.8611257, -31.9503359],
           [115.8612686, -31.9503967], [115.861276, -31.950628], [115.8613092, -31.950646], [115.8613475, -31.9506252],
           [115.8613671, -31.9506344], [115.8613689, -31.9506794], [115.8613477, -31.9506898], [115.8613073, -31.9506775],
           [115.8612769, -31.9506908], [115.8612816, -31.9508582], [115.8611495, -31.9509259], [115.8610161, -31.9508659],
           [115.8609182, -31.9509179], [115.8607482, -31.950838], [115.8607455, -31.9508055], [115.860613, -31.9507472],
           [115.8606057, -31.9506151], [115.8605682, -31.9505962], [115.8605358, -31.9506127], [115.8605177, -31.9506043],
           [115.8605148, -31.9505585], [115.8605334, -31.9505496], [115.8605675, -31.950565], [115.8606045, -31.9505474],
           [115.8606009, -31.9504521], [115.8605995, -31.9504143]]
# The glazed space-frame awning at the west entrance (way 1573614228).
AWNING = [[115.8606009, -31.9504521], [115.8605632, -31.9504359], [115.8604678, -31.9504863], [115.860468, -31.9505184],
          [115.8605334, -31.9505496], [115.8605675, -31.950565], [115.8606045, -31.9505474], [115.8606009, -31.9504521]]

# Traced from the aerial view, [lon, lat].
CENTRAL = [[115.860672, -31.9504425], [115.8607927, -31.9503742], [115.8609357, -31.9504371], [115.8610073, -31.950469],
           [115.8610117, -31.9507573], [115.8609715, -31.9507535], [115.8608866, -31.9507952], [115.8606809, -31.9507042]]
PLANT = [[115.8610073, -31.950469], [115.861153, -31.9505221], [115.861153, -31.950689], [115.8610117, -31.9506169]]
PAVILION = [[115.8610117, -31.9506169], [115.861153, -31.950689], [115.8611414, -31.9507004], [115.8610117, -31.9507573]]
LIFT = [115.860921, -31.9502824]    # the centre of the lift's head
TOWER_N = [[115.8609715, -31.9503249], [115.8610028, -31.9503059], [115.8610341, -31.9503249], [115.8610341, -31.9503552],
           [115.8610028, -31.9503704], [115.8609715, -31.9503552]]
TOWER_W = [[115.86052, -31.9505638], [115.8605468, -31.9505449], [115.8605781, -31.9505638], [115.8605781, -31.9505866],
           [115.8605468, -31.9506018], [115.86052, -31.9505866]]
LANDING_E = [[115.8612397, -31.9506435], [115.861271, -31.9506268], [115.8613023, -31.9506435], [115.8613023, -31.95067],
             [115.861271, -31.9506852], [115.8612397, -31.95067]]
TOWER_E = [[115.8613068, -31.9506397], [115.8613381, -31.9506245], [115.8613694, -31.9506397], [115.8613694, -31.9506662],
           [115.8613381, -31.9506814], [115.8613068, -31.9506662]]


def draw(h):
    s = h.site(58, OUTLINE[0][1], OUTLINE[0][0])
    part = h.part
    def ring(pts):
        return pts + [pts[0]] if pts[0] != pts[-1] else pts
    p = []

    # The ring of galleries, to the parapet round the rooftop deck.
    p.append(part(OUTLINE, 0, 14.5))
    # The taller central block of hexagonal halls, and its eastern plant hall.
    p.append(part(ring(CENTRAL), 14.5, 23.5))
    p.append(part(ring(PLANT), 14.5, 22.0))
    # The 2021 bar pavilion on the deck, bronze and glass, one storey against the central block.
    p.append(part(ring(PAVILION), 14.5, 19.0))
    # The hexagonal stair towers at the tips, and the landing beside the east one.
    p.append(part(ring(TOWER_N), 0, 17.5))
    p.append(part(ring(TOWER_W), 14.5, 17.5))
    p.append(part(ring(TOWER_E), 14.5, 17.5))
    p.append(part(ring(LANDING_E), 14.5, 15.5))
    # The glazed space-frame awning over the west entrance.
    p.append(part(AWNING, 4.5, 5.5))

    # The 2021 lift: a sharp three-sided shaft standing off the north tip, its head cut on a slope, and the sky bridge
    # from it to the deck.
    a, o = s.of(LIFT)
    p.append(part(s.ring([(a - 2.4, o - 1.4), (a + 2.4, o - 1.4), (a, o + 2.6)]), 0, 21.5, 2.5, 'skillion'))
    # The bridge runs due south from the shaft to the deck, about 9 m (south is along -0.53, out +0.848 here).
    sa, so, w = -0.530, 0.848, 1.3
    p.append(part(s.ring([(a + sa * t + so * d, o + so * t - sa * d) for t, d in ((1.5, -w), (10.5, -w), (10.5, w), (1.5, w))]),
                  13.6, 15.0))

    # Its mark: the plaza facade, block panels over the colonnade, the central block above, the sharp lift at the left.
    mark = ['.#.........',
            '.##........',
            '.##..####..',
            '.##.######.',
            '.##.######.',
            '.##########',
            '.##########',
            '.##########',
            '.##.#.#.#.#',
            '.##.#.#.#.#',
            '###########']
    return {'o': [OUTLINE], 'p': p, 'v': 148, 'g': mark}
