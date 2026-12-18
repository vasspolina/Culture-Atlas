"""Teatro di San Carlo, Naples (Giovanni Antonio Medrano with Angelo Carasale, 1737; facade Antonio Niccolini, 1809 to
1810; hall rebuilt by Niccolini after the fire of 1816).

OpenStreetMap outlines the theatre (way 29403569, 'Teatro di San Carlo', wikidata Q628491) as one block with no
height. The outline matches the satellite view (Esri World Imagery): a block about 90 m by 58 m against the north end
of the Palazzo Reale, with the Galleria Umberto I across Via San Carlo to the west and the palace gardens to the east.
That outline is kept here. The pin sits on the building, over the auditorium.

Sources: it.wikipedia (hall 22 by 28 m and 23 m high inside; stage 34 by 33 m; the royal box backs onto the palace,
so the stage lies at the north end); photographs on Wikimedia Commons of the Via San Carlo front ('Teatro San Carlo
(Naples)-exterior') and of the short south front on Piazza Trieste e Trento; the satellite view for the roofs (a tall
gabled stage house at the north, the lower auditorium roof south of it, a long low range on the garden side). The
stage house's 35 m comes from a single trade article and is not confirmed. Every other height is estimated from the
photographs: the arcade and its terrace 11.5 m, the cornice of the Ionic loggia 24.5 m, the attic 28.5 m (the statue
group on it is left out); the stage and auditorium plan sizes follow the published figures; the side ranges are
estimates.

`along` runs south-south-east (bearing 149) down Via San Carlo from the north-west corner of the outline, to 90 m at
Piazza Trieste e Trento; `out` runs west-south-west, toward Via San Carlo: the main front is at out = 0 and the garden
side at out = -58.
"""


def draw(h):
    s = h.site(149, 40.8376004, 14.249234)
    part = h.part
    outline = [[[14.2499117, 40.8377569], [14.2497511, 40.8376848], [14.2496824, 40.8377724], [14.2496655, 40.837794],
                [14.249234, 40.8376004], [14.2492509, 40.8375792], [14.249632, 40.8370993], [14.2497376, 40.8369641],
                [14.2497822, 40.8369042], [14.2500073, 40.8370057], [14.2503724, 40.8371694], [14.2499117, 40.8377569]]]
    p = []
    # The front range on Via San Carlo: a lower north end, Niccolini's centre, and the south end on the piazza.
    p.append(part(s.box(0.5, 26, -9, 0), 0, 21.0))
    p.append(part(s.box(68, 90, -9, 0), 0, 24.0))
    # The centre: the rusticated arcade of five arches standing forward with its terrace, the Ionic loggia set back
    # behind it to the cornice, and the attic over that.
    p.append(part(s.box(26, 68, -6, 0), 0, 11.5))
    p.append(part(s.box(26, 68, -13, -6), 0, 24.5))
    p.append(part(s.box(28, 66, -11, -7), 24.5, 28.5))
    # The north band behind the front range, ahead of the stage.
    p.append(part(s.box(0.5, 5, -42, -9), 0, 21.0))
    # The stage house (34 by 33 m), the tallest part, under a gabled roof.
    p.append(part(s.box(5, 39, -42, -9), 0, 35.0, 6.0, 'gabled'))
    # The auditorium, with its roof drum over Cammarano's ceiling.
    p.append(part(s.box(39, 76, -42, -9), 0, 29.0, 5.0, 'hipped'))
    # The south end behind the piazza front, where the theatre meets the palace.
    p.append(part(s.box(76, 90, -42, -9), 0, 24.0))
    # The long lower range on the garden side (foyer and services).
    p.append(part(s.box(14.5, 90.3, -57.8, -42), 0, 17.0))
    # Its mark: Niccolini's front, the statue on the attic, the loggia of columns, and the arcade of five arches.
    mark = ['.....#.....',
            '..#######..',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The front faces west-south-west onto Via San Carlo: the camera looks east-north-east, from the Galleria.
    return {'o': outline, 'p': p, 'v': 59, 'g': mark}
