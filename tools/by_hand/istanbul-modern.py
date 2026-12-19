"""Istanbul Modern, Tophane Iskele Caddesi, Karakoy (Renzo Piano Building Workshop with Arup, 2019 to 2023; opened 4 May 2023).

The museum's own building on the Galataport waterfront, which replaced the converted Entrepo No. 4. OpenStreetMap
outlines it (way 1017910432, tourism=gallery) as a plain rectangle of 108.5 by 42.5 m with no height; the rectangle fits
the roof in Esri World Imagery and is kept as the outline. Sources: RPBW's and Arup's project pages and the museum's
"New Museum Building" page (five levels, three above ground; a glazed ground floor set back under the main body;
ground-floor columns nine metres high, 60 cm across, under the cantilevered upper floor; a 450 sq m roof deck on a
shallow water plane); the park-side photographs on Dezeen (2023, frontal elevation and a three-quarter view from the
north-east corner) and on Wikimedia Commons ("Istanbul Modern 2023.jpg", "Istanbul Modern binasi 2023 Agustos.jpg",
"Istanbul Modern in September 2023.jpg", "Istanbul Modern (10072023).jpg"); and the aerial view, which shows the
canopy over the roof deck as a block about 24 by 38 m, 27 to 51 m from the north-east end. No height is published: the
heights are estimated from the frontal elevation, scaled by its 108.5 m length and checked against the nine-metre
columns: the clad upper body to 17 m, its underside at the two open ends 9 m, the second-floor slab in the middle about
10 m, the walkways at about 5 and 10 m, the glass lantern on the roof to about 19.5 m and the canopy over it to about
20 m. The sea side was not seen in any photograph and is drawn like the park side, the glazed base set back 3 m.
`along` runs north-east along the waterfront, from the south-west end (along = -48.9, on Meclis-i Mebusan Caddesi) to
the north-east end (59.6, towards the clock tower); `out` runs south-east, from the park face (out = -26.1) to the
Bosphorus face (16.4).
"""


def draw(h):
    s = h.site(58.35, 41.025911, 28.982812)
    part = h.part
    a_sw, a_ne, o_park, o_sea = -48.9, 59.6, -26.1, 16.4
    outline = s.box(a_sw, a_ne, o_park, o_sea)
    p = []
    # The glazed base: ground and first floor, set back under the body, between the two open ends.
    p.append(part(s.box(-29.6, 46.5, o_park + 2.6, o_sea - 3.0), 0, 10.2))
    # The clad body ("three stacked volumes"): the two wings, raised 9 m clear over the open ends ...
    p.append(part(s.box(30.0, a_ne, o_park, o_sea), 9.0, 17.0))
    p.append(part(s.box(a_sw, -17.3, o_park, o_sea), 9.0, 17.0))
    # ... and between them the second floor: the box that carries the sign, the recessed bay beside it, and the bay
    # of the open steel stair, set back behind the stair.
    p.append(part(s.box(-11.6, 23.1, o_park, o_sea), 10.2, 17.0))
    p.append(part(s.box(-17.3, -11.6, o_park + 2.0, o_sea), 10.2, 16.3))
    p.append(part(s.box(23.1, 30.0, o_park + 5.0, o_sea), 10.2, 17.0))
    # The walkways along the park face: one over the base at the first floor, one along the body at the second.
    p.append(part(s.box(-26.9, 46.5, o_park, o_park + 2.6), 5.0, 5.4))
    p.append(part(s.box(-44.3, 54.6, o_park - 1.9, o_park), 10.2, 10.6))
    # The nine-metre columns and the round mechanical funnels under the two open ends.
    for a, o in ((56.0, -22.0), (56.0, -8.0), (56.0, 6.0), (49.5, -22.0), (49.5, 12.5),
                 (-45.5, -22.0), (-45.5, -8.0), (-45.5, 6.0), (-36.0, -22.0), (-36.0, 12.5)):
        p.append(part(s.circle(a, o, 0.4, 12), 0, 9.0))
    for a, o, r, top in ((53.0, -15.0, 1.6, 7.5), (53.0, 0.0, 1.6, 7.5), (-40.0, -15.0, 1.6, 7.5),
                         (-40.0, -1.0, 1.6, 7.5), (-33.0, 6.0, 1.6, 7.5)):
        p.append(part(s.circle(a, o, r, 16), 0, top))
    # On the roof: the glass lantern over the stair, and the thin canopy over it and the viewing deck.
    p.append(part(s.box(10.8, 30.4, o_park + 1.0, o_park + 14.0), 17.0, 19.5))
    p.append(part(s.box(9.5, 33.5, o_park - 1.5, o_park + 38.0), 19.5, 20.2))
    # Its mark: the park face, the canopy on its lantern over the long raised body, the base between the open ends.
    mark = ['..####.....',
            '...##......',
            '###########',
            '###########',
            '#.#######.#',
            '#.#######.#']
    # Seen from the park and the plaza on the land side, looking south-east at the face that carries the name.
    return {'o': [outline], 'p': p, 'v': 148, 'g': mark}
