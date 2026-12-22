"""STPI - Creative Workshop & Gallery, 41 Robertson Quay, Singapore: a 19th-century riverside warehouse (OpenStreetMap
gives start_date 1920), restored and opened as the Singapore Tyler Print Institute on 10 April 2002. STPI occupies the
whole building (workshop, paper mill, gallery, artist studio and apartments, about 4,000 m2 by Wikipedia), so the
record has a building of its own; a restaurant rents part of the arcade on the west side.

Sources: the OpenStreetMap outline (way 172748993, named for STPI, address 41 Robertson Quay), which matches the red
tiled roof on Esri World Imagery closely; that aerial view for the roof plan; two photographs of the south corner on
Wikimedia Commons ("STPI's Facade 2015.jpg", "STPI Facade 1 July 2015.JPG"): two storeys, a ground-floor arcade of
round arches, arched shuttered windows above, a chamfered corner with the entrance, hipped roofs of red tiles behind
a deep eave.

Published: none of the heights. Plan from the mapped outline (about 77 by 31 m). Estimated: eaves at 9.5 m (an
arcade storey of about 5 m and an upper storey of about 4.5 m, read against the doors in the photographs), roofs of
about 2.8 m on ranges about 9 m deep. The roof plan, read from the aerial view: a southern block of perimeter
ranges round two open light wells with a cross range between them, a flatter link, and a northern block of two long
ranges with a narrow well between. Courts are left open; the exact widths of the ranges are estimates.

`along` runs north-north-west (bearing 340) up the long east side from the south corner on the river front; `out`
runs east-north-east, so the river front (Robertson Quay) is along = 0 and the west side, facing Riverside 48, is at
out = -3.5 to -6.6. The pin (1.29, 103.84) is rounded and stands about 130 m south-south-west of the building, in
the river.
"""

EAVE = 9.5
ROOF = 2.8


def draw(h):
    s = h.site(340, 1.2907853, 103.840242)
    part = h.part

    def w(a):           # the west side's out at a given along (the side is slightly skewed)
        return -3.5 - (a - 2.6) * 3.1 / 69.8

    outline = s.ring([(0.0, 0.0), (0.6, 27.4), (77.6, 27.0), (76.9, -2.4), (72.4, -6.6), (2.6, -3.5)])
    p = []

    def rng(a0, a1, o0, o1, shape='hipped', top=EAVE + ROOF, roof=ROOF):
        p.append(part(s.ring([(a0, o0), (a1, o0), (a1, o1), (a0, o1)]), 0, top, roof, shape))

    # Southern block: perimeter ranges round two light wells, a cross range between them.
    p.append(part(s.ring([(0.0, 0.0), (0.4, 18.0), (9.0, 18.0), (9.0, w(9.0)), (2.6, -3.5)]), 0, EAVE + ROOF, ROOF,
                  'hipped'))                                          # river front, west part, with the corner
    rng(0.2, 9.0, 17.0, 27.4)                                         # river front, east part
    p.append(part(s.ring([(9.0, w(9.0)), (44.0, w(44.0)), (44.0, 4.5), (9.0, 4.5)]), 0, EAVE + ROOF, ROOF, 'hipped'))
    rng(9.0, 44.0, 18.0, 27.2)                                        # east range
    rng(24.0, 31.0, 4.5, 18.0, 'gabled')                              # cross range
    # The link between the blocks: flatter roof at the eaves.
    p.append(part(s.ring([(44.0, w(44.0)), (51.0, w(51.0)), (51.0, 27.1), (44.0, 27.2)]), 0, EAVE + 0.8))
    # Northern block: two long ranges, end ranges across, a narrow well between.
    p.append(part(s.ring([(51.0, w(51.0)), (72.4, -6.6), (76.9, -2.4), (77.3, 9.0), (51.0, 9.0)]), 0, EAVE + ROOF,
                  ROOF, 'hipped'))
    rng(51.0, 77.5, 13.0, 27.0)
    rng(51.0, 57.0, 8.0, 14.0, 'gabled')
    rng(70.0, 77.2, 8.0, 14.0, 'gabled')

    return {
        'o': [outline],
        'p': p,
        'v': 25,
        'g': [
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }
