"""Museum of the Macedonian Struggle (for Statehood and Independence), Skopje: the neoclassical block of the Skopje 2014
project on the left bank of the Vardar, by the north end of the Stone Bridge, between the National Theatre and the
Holocaust Memorial Center, with the Archaeological Museum further east along the quay.

Chief architect Zoran Jordanovski; built 2008 to 2011 by Beton Štip, opened 8 September 2011 (Macedonian Wikipedia).
Published: 6,435 m2 net floor area, a stained-glass dome over the central hall. Not published: any dimension, so the
rest is measured. The footprint is OpenStreetMap's (way 172180530, name tag 'Museum of the Macedonian struggle'): a
plain rectangle 70.0 by 23.5 m, its long side running south-east along the river; the photographs agree (four arched
bays on the short side, against some twenty on the long one). Heights are scaled from a square-on Commons photograph
of the river front (Skopje_-_Museum_of_the_Macedonian_Struggle.jpg), taking the front as 70 m: cornice about 13 m
above the terrace the building stands on, three storeys (the top one a row of small arched windows under the cornice),
a flat roof hidden behind the cornice, and in the middle a low drum about 14 m across under a shallow ribbed dome whose
crown stands about 17.5 m up, with a small lantern and a mast. Oblique and night views (Muzej_na_VMRO_019.JPG,
Museum_of_the_Macedonian_Struggle_2.jpg, Museum_des_Makedonischen_Kampfes_(Skopje).jpg) show the drum set back from the
front, so it stands over the middle of the plan. The river side drops a storey to the quay; that terrace wall is left out.

along: from the north corner of the mapped rectangle, south-east along the river front (bearing 136 degrees), 0 to 70 m.
out: square to it, south-west towards the river, 0 (street side) to 23.5 m (river front).
"""


def draw(h):
    s = h.site(136, 41.998285, 21.432942)
    L, D = 70.0, 23.5
    P = h.part
    parts = [
        P(s.box(0, L, 0, D), 0, 12.9),                                  # the block, three storeys
        P(s.box(-0.4, L + 0.4, -0.4, D + 0.4), 12.9, 13.6),             # cornice
        P(s.circle(L / 2, D / 2, 7.0), 13.6, 15.0),                     # drum
        P(s.circle(L / 2, D / 2, 7.4), 15.0, 15.4),                     # the drum's cornice and balustrade
        P(s.circle(L / 2, D / 2, 6.8), 15.4, 17.8, 2.4, 'dome'),        # shallow ribbed dome
        P(s.circle(L / 2, D / 2, 0.9, 12), 17.8, 18.5, 0.4, 'dome'),    # lantern
        P(s.circle(L / 2, D / 2, 0.12, 6), 18.5, 21.0, 1.0, 'cone'),    # mast
    ]
    return {
        'o': [s.box(0, L, 0, D)],
        'p': parts,
        'v': 46,          # looking north-east, at the river front across the Vardar
        'g': ['....###....',
              '...#####...',
              '..#######..',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.###.#.#',
              '#.#.#.#.#.#',
              '###########'],
    }
