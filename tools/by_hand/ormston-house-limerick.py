"""Ormston House, 9-10 Patrick Street, Limerick: the former Ormston House store, Nos. 9-11 Patrick Street, on the corner
of Patrick Street and Ellen Street.

The record is an organisation, the contemporary art gallery and resource centre founded in 2011 (it holds the ground
floor and basement on a long lease from Limerick City and County Council); by the organisation rule it is drawn as
the building it occupies. An Italianate commercial block of 1872 (architect unknown), named for Jack Ormston, who
opened Limerick's first self-service supermarket in it in 1961; the upper floors were gutted and refitted around 1990.

Sources: OpenStreetMap way 457189836 ('Ormston House', tourism=gallery, heritage=yes) and the adjoining way 457189842,
which together make a clean rectangle of 20.0 by 17.7 m; Patrick Comerford's blog (16 May 2017) with three
photographs, and Archiseek ("1872 - Ormston House, Nos.9-11 Patrick St."). Published: 1872; "seven-bay, three-storey"
on the main front, the first and second floors in two paired end bays and three bays at the centre between
Corinthian pilasters, over a limestone shopfront arcade that runs round both street fronts. The photograph from the
corner shows the seven-bay front and a shorter return of three bays, a flat top behind a deep cornice and blocking
course, and no roof visible from the street. The seven-bay front is taken to be the one on Patrick Street, since
three house plots (9-11) and seven bays need the full 20 m; the two OSM ways are joined so the whole front is drawn.

Estimated from the photograph: the arcade 5.2 m (with its entablature to 5.8 m), first floor to 10.4 m, second
floor to 14.0 m, cornice and blocking course to 15.4 m. Comerford mentions a flat-roofed recessed top floor of the
early 1990s; no photograph or aerial view seen shows it, so it is not drawn.

`along` runs south-west down Patrick Street (bearing 218.9) from the corner with Ellen Street; `out` runs square to
it, to the north-west, so the Patrick Street front is at out = 0 and the building lies at out = 0 to -17.7; the
Ellen Street front is at along = 0. The pin stands in the middle of Patrick Street, about 8 m in front of the
building.
"""


def draw(h):
    s = h.site(218.9, 52.6650651, -8.6250941)
    part = h.part
    L, D = 20.0, -17.7
    p = []
    # The limestone shopfront arcade, a little proud of the upper walls on both street fronts.
    p.append(part(s.box(-0.3, L, D, 0.3), 0, 5.2))
    # Its entablature, the band between the arcade and the first floor.
    p.append(part(s.box(-0.45, L, D, 0.45), 5.2, 5.8))
    # The upper body: the first and second floors.
    p.append(part(s.box(0, L, D, 0), 5.8, 14.0))
    # The pilasters on the Patrick Street front: at the ends and either side of the three central bays.
    for a in (0.0, 5.6, 14.4, 19.4):
        p.append(part(s.box(a, a + 0.6, -0.25, 0.25), 5.8, 14.0))
    # The pilasters on the Ellen Street return.
    for o in (-0.6, -6.0, -11.4, -17.1):
        p.append(part(s.box(-0.25, 0.25, o, o + 0.6), 5.8, 14.0))
    # Cornice, then the blocking course over the flat top.
    p.append(part(s.box(-0.5, L, D, 0.5), 14.0, 14.6))
    p.append(part(s.box(0, L, D, 0), 14.6, 15.4))
    return {
        'o': [s.box(0, L, D, 0)],
        'p': p,
        'v': 150,
        'g': [
            '###########',
            '...........',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '...........',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }
