"""Anne Frank House, Prinsengracht 263-267, Amsterdam (front house 1635, rear annex 1739, cornice front 1740; museum
building on the corner of Westermarkt, 1999).

The museum is three street fronts on the east bank of the Prinsengracht: no. 263, the canal house with the Secret
Annex behind it; no. 265 beside it, bought by the foundation; and the newer museum building to the south, on the
corner of Westermarkt. Sources: the frontage photographed across the canal (Wikimedia Commons, "Amsterdam (NL),
Anne-Frank-Huis -- 2015 -- 7185.jpg"), the view from the Westerkerk tower ("Amsterdam Westerkerk Blick vom Turm
15.jpg"), the museum's cut-away scale model ("Anne Frank House Model.JPG"), the Wikipedia article and the museum's own
history page, and OpenStreetMap's outlines of nos. 263 and 265 and of the museum building (Dutch BAG footprints).
OpenStreetMap gives 17.9 m for nos. 263 and 265 and 18.5 m for the museum building, the only published heights.

Estimated: the two cornices at 16 m and the brick and glass museum fronts at about 20 m are scaled from the 2015
photograph, using no. 263's 5.8 m frontage. Front house, connecting part and annex split from the model in the
proportions 12.5 m, 3.3 m and 7.1 m of no. 263's 24 m plot. The model shows the front house with four storeys and a
roof whose ridge runs back from the canal, and the annex with four storeys and a gable roof whose ridge runs parallel
to the canal; its eave (11.8 m) and ridge (16.8 m) are estimates. No. 265's rear parts and the museum's back wing
stand at estimated heights.

`along` runs north up the canal front (bearing 28.8) from the party wall between nos. 263 and 265; `out` runs into the
block, away from the water. No. 263 is along 0 to 5.8, no. 265 along -5.9 to 0, the museum building along -28.7 to -5.9.
"""

RING_263 = [(5.8, 0.0), (5.5, 22.9), (5.5, 24.1), (-0.3, 24.0), (-0.3, 21.4), (-0.2, 16.7), (-0.1, 13.4), (0.0, -0.1)]
RING_265 = [(-0.1, 13.4), (-3.7, 13.4), (-3.7, 16.7), (-0.2, 16.7), (-0.3, 21.4), (-6.1, 21.3), (-5.9, 0.0), (0.0, -0.1)]
RING_MUSEUM = [(-11.8, 22.8), (-11.9, 39.6), (-28.9, 39.5), (-28.9, 33.7), (-19.9, 33.8), (-19.9, 25.1), (-28.8, 25.0),
               (-28.8, 21.3), (-28.6, -0.2), (-5.9, 0.0), (-6.1, 22.8)]


def draw(h):
    s = h.site(28.8, 52.375299, 4.884026)
    part = h.part
    p = []

    # No. 263. The front house: four storeys behind the 1740 cornice, its roof's ridge running back from the canal.
    p.append(part(s.box(0, 5.8, 0, 12.5), 0, 17.9, 2.9, 'gabled'))
    p.append(part(s.box(0, 5.8, 0, 0.7), 15.0, 16.0))                  # the cornice front, standing above the eave
    # The low connecting part with the landing and the bookcase, between the front house and the annex.
    p.append(part(s.box(0, 5.8, 12.5, 15.8), 0, 9.5))
    # The Secret Annex: four storeys and an attic under a gable roof whose ridge runs parallel to the canal.
    annex = part(s.box(0, 5.8, 15.8, 22.9), 0, 16.8, 5.0, 'gabled')
    annex[6] = 1
    p.append(annex)
    p.append(part(s.box(-0.3, 5.5, 22.9, 24.0), 0, 4.0))               # a low lean-to at the back of the plot

    # No. 265: a front house of the same height and cornice, a narrow link and a rear building.
    p.append(part(s.box(-5.9, 0, 0, 13.4), 0, 17.9, 2.9, 'gabled'))
    p.append(part(s.box(-5.9, 0, 0, 0.7), 15.0, 16.0))
    p.append(part(s.box(-5.9, -3.7, 13.4, 16.7), 0, 9.5))
    p.append(part(s.box(-6.0, -0.2, 16.7, 21.3), 0, 11.0))

    # The museum building on the corner of Westermarkt: its whole outline as mapped, then the taller canal fronts
    # seen in the photograph: brick with a projecting sun screen, a glass stair bay, and the corner block.
    p.append(part(s.ring(RING_MUSEUM), 0, 18.5))
    p.append(part(s.box(-18.9, -5.9, 0, 12.0), 0, 20.0))
    p.append(part(s.box(-18.9, -5.9, -0.6, 0.6), 19.4, 20.0))           # the sun screen along the top of the brick front
    p.append(part(s.box(-22.1, -18.9, 0, 12.0), 0, 20.0))
    p.append(part(s.box(-28.6, -22.1, 0, 14.0), 0, 21.0))

    o = [s.ring(RING_263), s.ring(RING_265), s.ring(RING_MUSEUM)]
    # Its mark: no. 263's canal front, three windows wide and four storeys tall under the straight cornice.
    mark = ['###########',
            '.#########.',
            '.#.##.##.#.',
            '.#########.',
            '.#.##.##.#.',
            '.#########.',
            '.#.##.##.#.',
            '.#########.',
            '.#.##.##.#.',
            '.#########.',
            '.#..##..##.']
    # Seen from across the Prinsengracht, as in the photographs: the camera looks east-southeast at the fronts.
    return {'o': o, 'p': p, 'v': 119, 'g': mark}
