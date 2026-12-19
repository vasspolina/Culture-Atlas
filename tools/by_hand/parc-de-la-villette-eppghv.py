"""Grande Halle de la Villette, Parc de la Villette (Jules de Mérindol with Louis-Adolphe Janvier, 1865 to 1867;
converted by Bernard Reichen and Philippe Robert, 1983 to 1985).

The record is the public body that runs the park and the Grande Halle; its pin (an OpenStreetMap lookup of the Grande
Halle) falls in the middle of the hall, so the hall is the building drawn. There is no mapped file; the outline is
OpenStreetMap's way 63971649, a rectangle of 241 by 87 m, kept as it is. Sources: the French Wikipedia article (245 m
long, 85 m wide, 19 m high: published), the photograph of the south end from the Place de la Fontaine aux Lions
(Wikimedia Commons, "Grande halle de la Villette, Paris 12 March 2016.jpg"), and Esri satellite imagery of the roof.
OpenStreetMap's parts give a 31 m strip at 17 m and a ridge strip at 19 m, which the photograph confirms.

Estimated from the photograph, scaled on the 87 m width and the 19 m height: the low canopy on the cast-iron columns
round the hall at 6 m, the eaves of the broad pitched roof at 7 m, the glazed clerestory of the long lantern 26 m wide
with its eaves at about 14.4 m, and the lantern's own roof, 30 m wide, up to the 19 m ridge. The lantern runs the full
length, as the satellite view shows. Left out as too small to read: the glazed panel set flush in the lantern roof
near the south end (OpenStreetMap's glass part) and the rows of ventilation hoods, about 1 m high, on the side roofs.

`along` runs up the hall from its south end (the end on the square) to the north; `out` runs across it from the west
side (by the Galerie de la Villette) to the east side (by the park lawns).
"""


def draw(h):
    # Frame on the south-west corner of OpenStreetMap's outline, along the west side.
    s = h.site(324.0, 48.8898046, 2.3913075)
    part = h.part
    L, W = 241.4, 87.2
    p = []
    # The canopy on the columns that rings the hall, at the height of the column heads.
    p.append(part(s.box(0, L, 0, W), 0, 6.0))
    # The hall and its broad pitched roof, eaves at 7 m, its ridge hidden inside the lantern.
    p.append(part(s.box(0, L, 3.0, W - 3.0), 0, 15.0, 8.0, 'gabled'))
    # The lantern: the glazed clerestory rising out of the roof, then its own low gabled roof that overhangs it.
    p.append(part(s.box(0, L, 30.6, 56.6), 10.0, 14.4))
    p.append(part(s.box(0, L, 28.6, 58.6), 14.0, 19.0, 4.6, 'gabled'))
    # The ground the hall covers, as OpenStreetMap outlines it (way 63971649).
    o = [[2.3893726, 48.8915613], [2.3909764, 48.8901052], [2.3913075, 48.8898046], [2.3916305, 48.8899577],
         [2.3918023, 48.8900402], [2.3919726, 48.890122], [2.3922716, 48.8902637], [2.3919418, 48.8905631],
         [2.3903366, 48.8920203], [2.3900263, 48.8918733], [2.3896842, 48.8917089], [2.3893726, 48.8915613]]
    # Its mark: the south end, the lantern's gable over the long low roof on its columns.
    mark = ['...#####...',
            '..#######..',
            '..#.#.#.#..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the square at its south end, as in the photographs: the camera looks north-north-west up the hall.
    return {'o': [o], 'p': p, 'v': 324, 'g': mark}
