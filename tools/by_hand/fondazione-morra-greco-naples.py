"""Fondazione Morra Greco, in the west wing of Palazzo Caracciolo di Avellino, Largo Proprio d'Avellino 17, Naples.

The palace was begun at the end of the fourteenth century for the Gambacorta family, passed to the Caracciolo in 1596,
and was rebuilt from 1612 after Camillo Caracciolo bought the Benedictine monastery of San Potito opposite (1610). The
long block on the west side of Largo Proprio d'Avellino, which the foundation calls the palace's inner courtyard, is
what is left of the monastery: a front of seven arches on pillars with a continuous balcony above them, the first arch
carrying the building over Strada dell'Anticaglia. Maurizio Morra Greco bought it unit by unit from 1996 and held the
whole wing by 2007; it was restored from 2015 to 2019. The foundation lists a basement and four floors above ground.

Sources: Italian Wikipedia, "Palazzo Caracciolo di Avellino" (history, the seven arches, the arch over the street);
the foundation's venue page (floors, the largo as courtyard); the photograph "Palazzo Caracciolo di Avellino 2.jpeg"
(Wikimedia Commons), which looks north up the largo at the arcaded front: four rows of windows, the arches and
balcony on the lower half, a low tiled roof behind the eaves. OpenStreetMap maps the wing as one outline named
Palazzo Caracciolo di Avellino (way 271236135), with no height, and maps Strada dell'Anticaglia as covered where it
passes the wing's north end.

Published: the plan, taken from the mapped outline (about 41.7 m by 10.2 m), and the four floors above ground.
The foundation's own straight-on photographs of the front (history page) show a plain bay at the south end, then arches, the
last of them, at the north end, open over the street. Taking the bays as about 5.75 m (the front's length), the eaves come to
about 22 m, and the open arch to 4.8 m wide and 9 m high, drawn square at 8.5 m. The roof's rise of 2 m is estimated. The pilasters, blind arches and balcony are left out as facade ornament. The palace blocks on the
other sides of the largo are not drawn: no photograph or source here fixes their massing.

`along` runs north-north-west (bearing 336.3) along the wing, from its south-west corner; `out` runs east-north-east,
across the wing towards the largo, so the arcaded front is at out = 10.2 and the largo spans out = 11 to 25. Strada
dell'Anticaglia passes under the wing at along = 36.4 to 41.2. The pin stands in the largo, about 8 m east of the front.
"""

EAVES = 22.0     # from the bays in the photograph
ROOF = 2.0       # estimated
PASSAGE = 8.5    # from the photograph, the arch over Strada dell'Anticaglia


def draw(h):
    s = h.site(336.3, 40.8525198, 14.2573337)
    part = h.part
    outline = s.ring([(0.0, 0.0), (39.9, 0.0), (41.7, 0.0), (41.7, 10.1), (39.8, 10.2), (-1.0, 10.2)])
    p = [
        # The wing south of the street, to the eaves.
        part(s.ring([(0.0, 0.0), (36.4, 0.0), (36.4, 10.2), (-1.0, 10.2)]), 0, EAVES),
        # The north end, carried on the arch over Strada dell'Anticaglia.
        part(s.ring([(36.4, 0.0), (41.7, 0.0), (41.7, 10.1), (36.4, 10.2)]), PASSAGE, EAVES),
        part(s.ring([(41.2, 0.0), (41.7, 0.0), (41.7, 10.1), (41.2, 10.1)]), 0, PASSAGE),
        # The tiled roof over the whole wing.
        part(outline, EAVES, EAVES + ROOF, ROOF, 'hipped'),
    ]
    return {
        'o': [outline],
        'p': p,
        'v': 260,
        'g': [
            '...........',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
