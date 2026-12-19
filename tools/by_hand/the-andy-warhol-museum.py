"""The Andy Warhol Museum, 117 Sandusky Street, Pittsburgh: the Frick & Lindsay Company warehouse (William G. Wilkins Co.,
1911; additions 1918 and 1922, O. M. Topp), converted to the museum by Richard Gluckman with UDA Architects, 1994.

Sources: OpenStreetMap's footprint of the museum (way 1478475435, named, 117 Sandusky Street), a near square of
32.8 by 34.5 m that matches the 103 by 110 ft of the 1912 building notice (Father Pitt); two Wikimedia Commons views from
the corner of Sandusky and East General Robinson Streets ("The Andy Warhol Museum.jpg" and "Andy Warhol Museum,
Pittsburgh, 2015-06-17, 01.jpg"): seven storeys of white terracotta on both street faces under a deep cornice, a tall
ground floor, and a headhouse behind the far end of the General Robinson front; Gluckman Tang's photograph of the rear
face on Vulcan Way (1994): the brick back of the warehouse at full height on its northern half, then a stair and lift
tower that rises above the roof, a lower block one storey shorter, and the 1994 rear addition (administration and
theatre) as a plain box low in the south-west corner; Esri aerial imagery: three rows of skylight boxes on the main
roof, a lower roof to the south-west behind the full-height Sandusky range.
Published: seven floors, 88,000 sq ft, the 103 by 110 ft plan. Estimated from the photographs, at about 4 m a storey:
the cornice at 31.5 m, the tower at 35.5 m, the lower block at 27.5 m, the rear addition at 16 m, and where the lower
parts begin (about half way down the Vulcan Way face). No separate entrance building shows in any view; the entrance is
the Frick & Lindsay doorway in the Sandusky front, inside the warehouse.
`along` runs along East General Robinson Street from Vulcan Way (0) east to Sandusky Street (32.8); `out` runs from
General Robinson Street (0) south along Sandusky Street to the back (34.5). The frame's origin is the north-west corner.
"""


def draw(h):
    s = h.site(76.6, 40.4484926, -80.0027381)
    part = h.part
    W, D = 32.8, 34.5          # along General Robinson; along Sandusky
    top = 31.5                 # the cornice
    p = []
    # The warehouse at full height: the northern block across the whole General Robinson front, and the range behind
    # the Sandusky front that runs on to the back of the lot.
    p.append(part(s.ring([(0, 0), (W, 0), (W, D), (22.0, D), (22.0, 20.5), (0, 20.5)]), 0, top - 1.2))
    # The cornice: a deep band projecting over both street faces, standing above the roof behind it as a parapet.
    p.append(part(s.box(-0.3, W + 0.9, -0.9, 1.2), top - 1.2, top))
    p.append(part(s.box(W - 1.2, W + 0.9, -0.9, D), top - 1.2, top))
    # The back: the stair and lift tower on Vulcan Way, the lower block beside it, and the 1994 rear addition.
    p.append(part(s.box(0, 7.0, 17.5, 23.7), 0, 35.5))
    p.append(part(s.box(7.0, 22.0, 20.5, 30.5), 0, 27.5))
    p.append(part(s.box(16.5, 19.5, 24.0, 27.0), 27.5, 30.8))
    p.append(part(s.box(0, 22.0, 23.7, D), 0, 16.0))
    # Three rows of skylight boxes on the main roof, over the galleries.
    for o in (4.5, 10.0, 15.5):
        for a in (4.5, 10.0, 15.5, 21.0, 26.5):
            p.append(part(s.box(a - 1.2, a + 1.2, o - 1.2, o + 1.2), top - 1.2, top + 0.4))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[-80.0023619, 40.4485603], [-80.002339, 40.4484865], [-80.0022682, 40.4482585], [-80.0026443, 40.4481909],
         [-80.0027381, 40.4484926], [-80.0023619, 40.4485603]]
    # Its mark: the terracotta front under its cornice, rows of windows, the doorway in the tall ground floor.
    mark = ['###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.####.####.']
    # Seen from the corner of Sandusky and General Robinson, as in the photographs: the camera looks south-west.
    return {'o': [o], 'p': p, 'v': 225, 'g': mark}
