"""Museum of Memory, formerly the Gulag History Museum, 1st Samotyochny Lane 9 bldg 1, Moscow: a four-storey brick
apartment house of 1906 by Nikolai Zherikhov, derelict in the 1990s, rebuilt 2012 to 2014 for the Gulag History Museum
(opened here 2015, closed November 2024; reopened as the Museum of Memory on 22 June 2026). The rebuild clad the red
brick of the courtyard front in vertical copper strips (ru.wikipedia, "Музей истории ГУЛАГа").

Mapped in OpenStreetMap (way 79561160, "Музей памяти", old_name "Музей истории ГУЛАГа", 4 levels, hipped roof) as one
ring, about 61 by 12.7 m, the straight north side on the lane, the south side on the museum courtyard with two shallow
projections. That ring is kept as the outline and gives every plan position here. The Commons photograph "Музей
истории ГУЛАГа.jpg" (the courtyard front, seen square from the south) shows: two copper-clad wings either side of a
narrow recessed dark-brick stair bay with the entrance; four storeys; a dark set-back attic storey along each wing; a
small gabled roof house on each wing over a tall arched stair window; a single-storey copper porch under each wing,
which is how the two projections of the ring are drawn. Heights are estimated from that photograph scaled by the
mapped length (no published figures found): walls 15.5 m, attic to 17.8 m, gabled roof houses to 19.8 m, porches 4 m.
The depth of the roof houses and attic set-backs are guesses.

`along` runs east-south-east (bearing 107) along the lane front from the north-west corner; `out` runs south-south-west
into the courtyard. The camera looks north-north-east (v = 17) at the copper courtyard front.
"""

OUTLINE = [(60.8, 0.6), (60.6, 12.8), (58.0, 12.8), (58.0, 16.0), (42.6, 15.9), (42.6, 11.5), (18.0, 11.3),
           (17.9, 15.7), (2.2, 15.5), (2.2, 12.6), (-0.1, 12.6), (0.0, 0.0)]


def draw(h):
    s = h.site(107, 55.7772092, 37.6131911)   # the mapped north-west corner
    part = h.part
    W = 15.5
    p = [
        # the two copper wings and the recessed dark stair bay between them
        part(s.ring([(0.0, 0.0), (29.5, 0.2), (29.5, 11.4), (18.0, 11.3), (2.2, 12.6), (-0.1, 12.6)]), 0, W),
        part(s.box(29.5, 32.5, 0.3, 10.8), 0, W),
        part(s.ring([(32.5, 0.3), (60.8, 0.6), (60.6, 12.8), (42.6, 11.5), (32.5, 11.5)]), 0, W),
        # the single-storey copper porches on the courtyard
        part(s.box(2.2, 17.9, 11.4, 15.5), 0, 4.0),
        part(s.box(42.6, 58.0, 11.6, 15.9), 0, 4.0),
        # set-back attic storeys
        part(s.box(0.8, 28.8, 0.9, 10.8), W, 17.8, 0.8, 'hipped'),
        part(s.box(33.2, 60.0, 1.2, 11.0), W, 17.8, 0.8, 'hipped'),
        # stair head over the middle bay
        part(s.box(29.8, 32.2, 3.0, 8.0), W, 17.0),
        # gabled roof houses over the arched stair windows, gable to the courtyard
        part(s.box(12.0, 18.0, 3.5, 11.6), W, 19.8, 1.6, 'gabled'),
        part(s.box(41.8, 48.0, 3.5, 11.8), W, 19.8, 1.6, 'gabled'),
    ]
    return {
        'o': [s.ring(OUTLINE)],
        'p': p,
        'v': 17,
        'g': [
            '...........',
            '..#.....#..',
            '.###...###.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.##.##.##',
        ],
    }
