"""Ca' Rezzonico, Venice (Baldassare Longhena, from 1649; finished by Giorgio Massari, 1756), on the Grand Canal.

Plan: OpenStreetMap's outline and light court: a block about 55 m deep and 25 m wide, with a narrower wing at the garden
end. No published height was found: the heights are estimated from the canal front ("Ca' Rezzonico (Venice) crooped.jpg",
Wikimedia Commons), scaled by its width: cornice at about 21 m, the balconies' two cornices at about 7 and 13.5 m. The
garden end is from "CaRezzonico-pjt2.jpg" there (the wing's roof reaches the third storey, about 16 m); the roof is from
the straight-down aerial (Esri World Imagery). The landing stage and the wooden bridge beside it are left out. The
record's pin stands about 180 m west of the building. `along` runs from the garden to the canal, bearing 84; `out` runs
south; the canal front stands at along = 28.9.
"""


def draw(h):
    s = h.site(84, 45.4336, 12.3266)
    part = h.part
    court = [(-11.1, 4.1), (1.7, 4.0), (1.7, 11.4), (-11.1, 11.6)]
    p = [[[s.ring([(-25.9, -5.6), (28.3, -5.3), (28.2, 19.6), (-25.9, 19.0)]), s.ring(court)], 0, 21.0, 0, '', None, 0]]
    # The canal front: ground floor, and the two storeys of arches that each stand a little out over it on a cornice.
    p.append(part(s.box(28.2, 28.9, -5.6, 19.8), 0, 20.2))
    p.append(part(s.box(28.2, 29.6, -5.9, 20.1), 6.7, 7.4))
    p.append(part(s.box(28.2, 29.6, -5.9, 20.1), 13.3, 14.0))
    p.append(part(s.box(27.5, 30.0, -6.5, 20.6), 20.2, 21.2))
    # The tiled roof, falling outward on all sides and inward to the light court.
    p.append(part(s.box(2.2, 28.6, -5.4, 19.4), 21.0, 24.2, 3.2, 'hipped'))
    p.append(part(s.box(-25.9, -11.6, -5.4, 19.0), 21.0, 23.6, 2.6, 'hipped'))
    p.append(part(s.box(-20.0, 10.0, -5.4, 3.6), 21.0, 23.0, 2.0, 'gabled'))
    p.append(part(s.box(-20.0, 10.0, 12.0, 19.2), 21.0, 23.0, 2.0, 'gabled'))
    # The lower wing to the garden.
    p.append(part(s.ring([(-37.2, -10.9), (-32.9, -11.0), (-32.9, -6.4), (-25.9, -6.3), (-25.8, 11.6), (-33.4, 11.6),
                          (-33.3, 3.5), (-37.3, 3.4)]), 0, 15.0))
    p.append(part(s.box(-37.2, -25.9, -6.4, 3.4), 15.0, 17.0, 2.0, 'hipped'))
    p.append(part(s.box(-33.3, -25.9, 3.4, 11.6), 15.0, 16.6, 1.6, 'skillion'))
    p[-1][5] = 264
    o = [s.ring([(-37.1, -11.0), (-32.9, -11.0), (-32.9, -6.4), (-25.4, -6.3), (-11.9, -5.3), (26.5, -5.1), (28.9, -5.6),
                 (28.7, 19.8), (23.6, 19.7), (23.5, 19.1), (-25.9, 19.0), (-25.8, 11.6), (-33.4, 11.6), (-33.3, 3.5), (-37.3, 3.4)]),
         s.ring(court)]
    # Its mark: two storeys of arches over the water storey and its three doors.
    mark = ['###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.##.#.##.#',
            '####.#.####']
    # Seen from across the Grand Canal, a little from the south.
    return {'o': o, 'p': p, 'v': 285, 'g': mark}
