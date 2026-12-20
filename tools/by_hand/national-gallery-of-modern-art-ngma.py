"""National Gallery of Modern Art, New Delhi: Jaipur House (Arthur Blomfield, 1936 to 1938) and the New Wing
(A. R. Ramanathan and Snehanshu Mukherjee of Team, competition 1985, opened January 2009).

Jaipur House stands at the C-Hexagon round India Gate and faces it, to the west-north-west. Its butterfly plan
(a domed centre with four wings radiating to corner pavilions) is OpenStreetMap's outline, kept here as it is
(assets/buildings/<id>.json, way 369650195, tagged height 12), and so is the mapped dome, about 11 m across. On it,
from the Wikimedia Commons photographs of the entrance front (Jaipur House 2019, Jaipur House Delhi, National Gallery of
modern art DELHI): two storeys of banded sandstone to a cornice at 12 m (OSM's figure), a raised central block, a square
drum stage, and the saucer dome. The stage heights and the dome's top (about 24.5 m) are estimated from the photographs.

The New Wing stands behind, to the south-west, across a garden court and a free-standing colonnade (the architects'
own account on worksofteam.blogspot.com, with a photograph through the colonnade to the rear front of Jaipur House):
three orthogonal blocks over a continuous basement, 12,000 sq m of galleries (published). Its outline is OpenStreetMap's
way 369650194 (tagged 6 levels, no name; the gallery's entrance node lies on the road just south of it). I saw no
photograph of its massing, so it stands as one block at an estimated 17 m (three gallery floors over the ground).

`along` runs north-north-east (bearing 30) through the dome's centre, the line of Jaipur House's front; `out` runs
east-south-east, so the entrance front facing India Gate is at negative `out` and the New Wing at negative `along`.
"""


def draw(h):
    s = h.site(30, 28.610120, 77.234372)
    part = h.part
    house = [[[77.234728, 28.610095], [77.234792, 28.609976], [77.234621, 28.609905], [77.234556, 28.610024],
              [77.234461, 28.610029], [77.234457, 28.609967], [77.234268, 28.609976], [77.234271, 28.610038],
              [77.234171, 28.610042], [77.234099, 28.609941], [77.233945, 28.610026], [77.234027, 28.61014],
              [77.233965, 28.61025], [77.234121, 28.610318], [77.234188, 28.610199], [77.234314, 28.610193],
              [77.234317, 28.61024], [77.23444, 28.610234], [77.234437, 28.610187], [77.234572, 28.610181],
              [77.234649, 28.610295], [77.234808, 28.610212], [77.234728, 28.610095]]]
    wing = [[[77.2339009, 28.6089224], [77.2338118, 28.6090775], [77.2337841, 28.6091261], [77.233711, 28.6092551],
             [77.2337493, 28.6092705], [77.2337278, 28.6093111], [77.2339578, 28.6094147], [77.2339109, 28.6094918],
             [77.2336902, 28.6093823], [77.2336587, 28.6094241], [77.2336272, 28.60941], [77.2335649, 28.60951],
             [77.233546, 28.609549], [77.2334326, 28.6097258], [77.2337696, 28.6098592], [77.2338163, 28.6097726],
             [77.2338974, 28.609805], [77.2340369, 28.6095424], [77.2339933, 28.6095224], [77.234057, 28.6094076],
             [77.2341999, 28.609473], [77.2342025, 28.6095348], [77.2342381, 28.6095324], [77.2345278, 28.6096543],
             [77.2345512, 28.6096201], [77.2346042, 28.6096443], [77.2347873, 28.6093411], [77.2344399, 28.6091922],
             [77.2344144, 28.6092275], [77.2342743, 28.6093658], [77.2341999, 28.6093646], [77.2341985, 28.6093876],
             [77.2341409, 28.6093611], [77.2342723, 28.6091309], [77.2342321, 28.609108], [77.2342522, 28.6090738],
             [77.2339009, 28.6089224]]]
    p = [
        # Jaipur House: the two storeys of the butterfly to the cornice.
        [house, 0, 12.0, 0, '', None, 0],
        # The raised centre behind the entrance bay, then the square stage the dome sits on.
        part(s.box(-11, 11, -11, 11), 12.0, 15.0),
        part(s.box(-7.5, 7.5, -7.5, 7.5), 15.0, 18.0),
        # The saucer dome (mapped, about 11 m across).
        part(s.circle(0, 0, 5.6), 18.0, 24.5, 5.4, 'dome'),
        # The New Wing behind, one block at an estimated height.
        [wing, 0, 17.0, 0, '', None, 0],
    ]
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the India Gate side, looking east-south-east at the entrance front.
    return {'o': [house[0], wing[0]], 'p': p, 'v': 123, 'g': mark}
