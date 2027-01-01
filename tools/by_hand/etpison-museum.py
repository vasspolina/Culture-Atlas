"""Etpison Museum, Main Street, Koror, Palau (opened 1999): three floors faced in rough stone under one broad gable
that faces the street, the gable split by a slot with a carved pier standing in it, and a porch with a balcony
across the whole ground floor.

Sources: OpenStreetMap (way 437871132, named Etpison Museum) for the plan, 27 m across the front; photographs from
the museum's own site (etpisonmuseum.org) and visitors' pages, all with "Etpison Museum" in letters beside the door;
two of them show the east side with the red roof falling to the eaves. No aerial picture is to be had at a useful
zoom here.
Nothing is published. READ from the frontal photographs, scaled on the mapped width of the front (27.2 m): the
balcony rail 5.2 m, the eaves 8 m, the two peaks 15 m, the pier between them 13.5 m; good to about a metre, and only
as good as the mapped width. ESTIMATED: the depth of the porch, 2.5 m, and the rear wing on the west, which no
photograph shows, drawn flat at the eaves' height.
`along` runs with the street front, east-north-east (bearing 68.6); `out` runs to the street, south-south-east.
"""


def draw(h):
    s = h.site(68.6, 7.34533333, 134.48316667)
    w, e, back, wall, front = -15.2, 12.0, 1.9, 10.8, 13.3
    P = [h.part(s.box(w, e, wall, front), 0, 5.2),                  # porch and balcony
         h.part(s.box(w, e, back, wall), 0, 8.0),
         s.slope(((w, back), (w, wall)), ((-2.8, back), (-2.8, wall)), 8.0, 15.0),
         s.slope(((e, back), (e, wall)), ((-0.4, back), (-0.4, wall)), 8.0, 15.0),
         h.part(s.box(-2.8, -0.4, back, wall + 1.0), 0, 13.5),       # the carved pier in the slot
         h.part(s.box(w, 1.4, -6.9, back), 0, 8.0)]                 # rear wing
    o = s.ring([(w, -6.9), (1.4, -6.9), (1.4, back), (e, back), (e, front), (w, front)])
    return {'o': [o], 'p': P, 'v': 339, 'g': [
        '....#.#....',
        '...##.##...',
        '..###.###..',
        '.#########.',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#']}
