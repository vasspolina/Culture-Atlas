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

Estimated from the photograph: the arcade with its entablature to 5.8 m, first floor to 10.4 m, second floor to 14.0 m,
cornice and blocking course to 15.4 m, which is where the walls end. They are drawn plain: the shopfront's slight
projection, the pilasters, the courses and the cornice are left out. Comerford mentions a flat-roofed recessed top floor of the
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
    # Three storeys, plain walls up to the top of the blocking course, flat on top.
    p.append(part(s.box(0, L, D, 0), 0, 15.4))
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
