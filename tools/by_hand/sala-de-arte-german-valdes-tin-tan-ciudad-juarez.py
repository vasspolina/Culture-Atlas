"""Sala de Arte German Valdes "Tin Tan", Begonias 620, Ciudad Juarez.

A small orange-brick hall on a corner: a plain flat-roofed box with narrow upright windows along the street, and a
taller square block that steps forward on the north front beside the entrance, over a ramp.

Sources: the photograph of the corner on the city culture institute's page (ipacult.org), which shows the north front
and the long west wall, and Esri World Imagery for the roof plan (about 21 by 20 m, with a notch at the southeast).
OpenStreetMap way 621653607 carries the name but is a rough four-corner sketch, shorter than the roof in the imagery;
the roof was traced and set against the next building (way 626069830), which it touches. Heights are estimated against
the glass door: walls 6.2 m, block 7.8 m. Nothing is published.

`along` is metres east of the point given, `out` metres south of it.
"""


def draw(h):
    s = h.site(90, 31.743208, -106.48617)
    part = h.part
    px = lambda pts: s.ring([((x - 500) * 0.09 + 1.3, (y - 500) * 0.09 + 6.0) for x, y in pts])
    p = []
    body = [(583, 660), (655, 645), (705, 607), (775, 605), (822, 790), (705, 818), (712, 862), (600, 881)]
    # The hall.
    p.append(part(px([(583, 660), (655, 645), (705, 634), (775, 618), (822, 790), (705, 818), (712, 862), (600, 881)]), 0, 6.2))
    # The taller entrance block, and the lower front east of it.
    p.append(part(px([(655, 600), (703, 590), (715, 640), (667, 652)]), 0, 7.8))
    p.append(part(px([(703, 603), (772, 588), (780, 622), (711, 638)]), 0, 5.6))
    # The rooftop skylight and the raised box beside it.
    p.append(part(px([(685, 672), (728, 666), (732, 712), (690, 717)]), 6.2, 6.9))
    p.append(part(px([(623, 662), (670, 654), (675, 700), (629, 708)]), 6.2, 6.8))
    # The ramp and landing before the door.
    p.append(part(px([(588, 641), (655, 626), (655, 645), (583, 660)]), 0, 0.6))
    return {
        'o': [px(body)],
        'p': p,
        'v': 138,
        'g': [
            '.####......',
            '.####......',
            '.##########',
            '.##########',
            '####.#.#.##',
            '#.##.#.#.##',
            '#.##.#.#.##',
            '#.##.#.#.##',
            '###########',
        ],
    }
