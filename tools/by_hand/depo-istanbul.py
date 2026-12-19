"""DEPO Istanbul: the former tobacco warehouse (Tutun Deposu) at Luleci Hendek Caddesi 12 / Koltukcular Cikmazi 1,
Tophane, Beyoglu, run by Anadolu Kultur. A masonry warehouse of about the 1920s with reinforced-concrete columns and
beams, timber floors and a timber-trussed roof, used for tobacco until the 1950s, a venue of the Istanbul Biennial
from 2005 and renovated by Plan A Mimarlik in 2008 (opened January 2009). A separate annex next door (renovated 2009)
is not drawn.

Which building: DEPO's own address (Koltukcular Cikmazi No. 1) and the street address (Luleci Hendek No. 12) meet at
one corner, where the lane Koltukcular Cikmazi leaves Luleci Hendek Caddesi; OpenStreetMap puts the node "Depo"
(amenity arts_centre) on that corner. The building there is the one large hipped tile roof of the block, square to
both streets, clearly seen on Google and Esri satellite imagery. OpenStreetMap cuts it into three unnamed slivers
(ways 569933330 to 569933332, the first tagged No. 14 and also covering the flat-roofed neighbour to the south-west),
so its own outline is not used. The outline here is the roof as measured on Google imagery (zoom 20), moved 2 m
south-east to allow for the lean of a tall building in the image and to sit against the mapped lane and street.

Published (arkiv.com.tr project page; DEPO's own listings): four storeys, 1,200 square metres, masonry outer walls,
timber trusses with the attic used as offices. The plan of about 18 by 16.5 m (300 square metres a floor, which
agrees with 1,200 over four floors) is measured from the imagery. One photograph seen (Istanbul Biennial 2009,
universes.art): a grey rendered front, four storeys of tall many-paned windows over a high painted ground storey,
under a deep eave. Estimated: a ground storey of 4.5 m and upper storeys of 3.8 m to an eave at 16 m, and a hipped
roof 4 m high. The street falls steeply to the south-east; the model stands on one level.

`along` runs south-west (bearing 222.5) along the front to Luleci Hendek Caddesi from the corner with the lane;
`out` runs north-west into the block, so the front is at out = 0 and the lane side at along = 0.
The record's pin (41.0278, 28.9815) stands on the Tophane-i Amire, about 290 m to the east-north-east.
"""

GROUND = 4.5    # the high ground storey
EAVE = 16.0    # four storeys: 4.5 m ground storey, three of 3.8 m
ROOF = 4.0      # hipped tile roof over the timber trusses


def draw(h):
    s = h.site(222.5, 41.02693, 28.978389)
    part = h.part
    outline = s.ring([(0.0, 0.0), (18.0, 0.0), (17.6, 17.8), (-0.7, 15.4)])
    # The walls: the high ground storey, then the three upper storeys to the eave.
    p = [part(outline, 0, GROUND), part(outline, GROUND, EAVE)]
    # The hipped roof, its deep eave carried 0.6 m past the walls.
    eaves = s.ring([(-0.6, -0.6), (18.6, -0.6), (18.2, 18.5), (-1.3, 16.0)])
    p.append(part(eaves, EAVE, EAVE + ROOF, ROOF, 'hipped'))
    return {
        'o': [outline],
        'p': p,
        'v': 285,
        'g': ['...#####...',
              '.#########.',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '###########'],
    }
