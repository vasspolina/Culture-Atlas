"""Royal Museums of Fine Arts of Belgium, the Palais des Beaux-Arts (Oldmasters Museum), Rue de la Regence 3, Brussels
(Alphonse Balat, opened 1880; the old masters moved in 1887).

There is no mapped file for this record. OpenStreetMap way 13423403 (building=public, unnamed) is the museum: the
museum's own node (Q377500) sits on it, Wikipedia's coordinates fall inside it, and it is the block on the Regence
behind Balat's columns. Its outline is kept here as `o`. It agrees within a metre or two with a Google satellite view.
That view shows the roofs: a front range on the street with a corner pavilion at each end; a ring of top-lit
galleries; the tall central hall (the Forum) under a long glass lantern; a back range; and at the back a lower hipped
block with a round stair turret. The pin sits on the building, 7 m behind the facade.

Photographs: the main front on the Regence (Wikimedia Commons, Musees_Royaux_des_Beaux-Arts_Belgique_1101.jpg). It
shows four tall granite columns standing clear of the wall on pedestals, each carrying an entablature block and a
bronze statue, and three doors under round medallions behind them, with an attic over the middle. A 1910 street view
(Bruxelles (1910), Commons 14750595166) shows the whole front from the south-west: the lower wings with their relief
friezes, and the corner pavilions with attics. A 1910 interior view shows the galleries' glass roofs.

Published: architect and dates, the four columns with statues, the glazed galleries. Estimated from the photographs
(no heights are published): steps 2 m, columns to 14.5 m, the blocks on them to 17.5 m, statues to 21 m, the middle
attic 20.5 m, the wings and gallery ring 17 m with glass ridges at 20 m, corner pavilions 18.5 m with attics to 22 m,
the Forum walls 21 m with the lantern ridge at 25 m, the back block 17 m and its turret 18 m. Plan positions come from
the mapped outline and the satellite view. The ground falls away north-west behind the building; heights are given
from the Regence.

`along` runs south-west along the Rue de la Regence front from the pin; `out` runs north-west, into the building. The
front wall stands at out = -6.8, the columns stand out to -9, the main block covers along -6 to 39, and the front runs
from the north-east pavilion (along -19) to the south-west one (along 48).
"""


def draw(h):
    s = h.site(222)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The main block: front range, the ring of galleries and the back range, to the parapet.
    box(-6, 39, -6.8, 63, 0, 17.0)
    # The back range, under hipped roofs.
    box(-6, 39, 63, 75, 0, 20.0, 3.0, 'hipped')
    # Top-lit galleries down both sides and along the front, under glass ridges.
    box(26, 36, 8, 63, 17.0, 20.0, 3.0, 'gabled')
    box(-5.5, 3, 8, 63, 17.0, 20.0, 3.0, 'gabled')
    box(5.5, 22.5, 1, 6.5, 17.0, 19.0, 2.0, 'gabled')
    # The Forum, the tall central hall, with its long glass lantern.
    box(3.5, 24.5, 7, 62, 0, 21.0)
    box(8.5, 20.5, 9, 57, 21.0, 25.0, 4.0, 'hipped')
    # The corner pavilions at the two ends of the front, with their attics.
    box(36, 48.2, -9, 9.4, 0, 18.5)
    box(37.5, 46.7, -7.5, 8, 18.5, 22.0)
    box(-18.8, -5.2, -8.6, 8.7, 0, 18.5)
    box(-17.3, -6.7, -7.1, 7.2, 18.5, 22.0)
    # The middle of the front: the wall behind the columns and the attic above it.
    box(3.5, 25.5, -6.8, 1, 0, 17.5)
    box(5, 24, -6.6, 0, 17.5, 20.5)
    # The steps up from the Regence.
    box(2, 27, -11, -6.8, 0, 1.0)
    box(2.5, 26.5, -10, -6.8, 1.0, 2.0)
    # The four granite columns, each with its entablature block and a bronze statue on top.
    for a in (4.6, 11.1, 17.9, 24.4):
        p.append(part(s.circle(a, -8.2, 0.75, 16), 2.0, 14.5))
        box(a - 1.2, a + 1.2, -9.4, -6.8, 14.5, 17.5)
        box(a - 0.45, a + 0.45, -8.6, -7.8, 17.5, 21.0)
    # Behind, on lower ground: the hipped block and its round stair turret.
    box(12, 31, 75, 87.3, 0, 17.0, 4.0, 'hipped')
    p.append(part(s.circle(33.4, 80.3, 3.2, 20), 0, 18.0, 2.0, 'dome'))
    # Its mark: the four columns, each with its statue, the attic between them, the wings either side.
    mark = ['..#.#.#.#..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    outline = [[4.3573341, 50.8420501], [4.3575001, 50.8421719], [4.3576061, 50.842113], [4.3578859, 50.8419532],
               [4.3582109, 50.8417756], [4.3583029, 50.841841], [4.358343, 50.8418509], [4.3585065, 50.8417556],
               [4.3584872, 50.8417388], [4.3583809, 50.841663], [4.3583589, 50.8416751], [4.3583369, 50.8416595],
               [4.3582974, 50.8416238], [4.358269, 50.8416121], [4.3579912, 50.8413845], [4.3578771, 50.8413032],
               [4.3576823, 50.8414134], [4.3577702, 50.8414777], [4.3572336, 50.8417825], [4.3571931, 50.8417676],
               [4.3571905, 50.8418066], [4.3570847, 50.841865], [4.3570711, 50.8419267], [4.3571165, 50.8419529],
               [4.3570165, 50.8419902], [4.3571421, 50.8420844], [4.357162, 50.8420753], [4.3572101, 50.8421104],
               [4.3572265, 50.8421103], [4.3573341, 50.8420501]]
    # Seen from the Rue de la Regence, looking north-west at the columns.
    return {'o': [outline], 'p': p, 'v': 312, 'g': mark}
