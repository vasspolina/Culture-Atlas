"""Het HEM, Zaandam: the former Projectielfabriek, building 429 of the Artillerie Inrichtingen on the Hembrugterrein.

The projectile factory was built in 1956 with Marshall Plan money and opened in 1957 (Zaans Museum, municipal
monument); architect not found. Het HEM ran it as a house for contemporary culture from 2019 until the end of summer
2024 (hethem.nl, 17 June 2024). It is one long flat-roofed concrete bar of three storeys on the north bank of the
Noordzeekanaal, its land side lined with tall vertical concrete fins between two office heads with large windows, the
words Het HEM painted down the step where the hall meets the narrower west wing (Zaans Museum photographs, 2022).

There is no mapped file for this record. The footprint is the BAG outline (OpenStreetMap way 397513627, "Projectielfabriek
- gebouw 429", and the same outline in 3D BAG, NL.IMBAG.Pand.0479100000000070), which the PDOK aerial photograph
confirms: about 197 m long and 24 m wide, the west wing 20.5 m wide. Heights are measured, not estimated: 3D BAG's
LoD 2.2 roof from AHN laser scans stands at NAP 13.55 m over ground at NAP 1.20 m, so 12.3 m; on it a plant room at
the step, 14.5 m, two small roof boxes at 13.3 m, and a slender stack or mast of about 2 m2 to 24.8 m; along the north
side of the east head a canopy at 2.8 m. The roof rings are 3D BAG's, turned from RD New into degrees with the
Schreutelkamp polynomial (within about 0.3 m of the OpenStreetMap corners). The splits between the west head, the west
wing, the hall and the east head follow the roof joints and the lighter roofs of the two heads in the aerial photograph;
all four stand at the same measured height.

`along` runs east-south-east along the bar (bearing 101.3), from the west head to the east head; `out` runs
south-south-west, to the canal. The pin, Warmperserij 1, falls in the east head.
"""

MAIN = [[4.8347601, 52.4200184], [4.8349495, 52.4199981], [4.834939, 52.4199553], [4.8364078, 52.4197757],
        [4.8364089, 52.4197792], [4.836859, 52.4197242], [4.8368678, 52.4197513], [4.8368732, 52.4197506],
        [4.8369229, 52.4199061], [4.8367132, 52.4199315], [4.8367135, 52.4199325], [4.8364783, 52.4199663],
        [4.8364915, 52.4199823], [4.836153, 52.4200234], [4.83613, 52.4199857], [4.8360772, 52.4199897],
        [4.8360748, 52.4200179], [4.8360768, 52.4200228], [4.8360743, 52.4200231], [4.8360735, 52.420033],
        [4.8349409, 52.4201705], [4.8349402, 52.4201692], [4.8349327, 52.4201374], [4.8348963, 52.4201357],
        [4.8348673, 52.4201421], [4.8348704, 52.420179], [4.834863, 52.4201799], [4.8348557, 52.4201578],
        [4.8340847, 52.4202521], [4.8340257, 52.4200706], [4.8347549, 52.4199815], [4.8347564, 52.4199924],
        [4.8347655, 52.4199912], [4.8347639, 52.4200001], [4.8347577, 52.4200012]]
PLANT = [[4.8349495, 52.4199981], [4.8347601, 52.4200184], [4.8347577, 52.4200012], [4.8347639, 52.4200001],
         [4.8347655, 52.4199912], [4.8347564, 52.4199924], [4.8347549, 52.4199815], [4.834792, 52.4199769],
         [4.8347908, 52.4199734], [4.834939, 52.4199553]]
BOX_HALL = [[4.83613, 52.4199857], [4.836153, 52.4200234], [4.8360735, 52.420033], [4.8360743, 52.4200231],
            [4.8360768, 52.4200228], [4.8360748, 52.4200179], [4.8360772, 52.4199897]]
BOX_WEST = [[4.8348963, 52.4201357], [4.8349327, 52.4201374], [4.8349402, 52.4201692], [4.8349409, 52.4201705],
            [4.8348704, 52.420179], [4.8348673, 52.4201421]]
STACK = [[4.8347901, 52.4199879], [4.8348068, 52.4199857], [4.8348109, 52.4200068], [4.8347886, 52.4200066]]
CANOPY = [[4.8367209, 52.4199545], [4.8364915, 52.4199823], [4.8364783, 52.4199663], [4.8367135, 52.4199325]]
OUTLINE = [[4.8347882, 52.4199714], [4.8347894, 52.4199749], [4.8340231, 52.4200686], [4.8340821, 52.42025],
           [4.8348531, 52.4201557], [4.8348604, 52.4201779], [4.8367183, 52.4199524], [4.8367106, 52.4199295],
           [4.8369203, 52.4199041], [4.8368706, 52.4197486], [4.8368652, 52.4197492], [4.8368563, 52.4197222],
           [4.8364063, 52.4197772], [4.8364052, 52.4197736], [4.8347882, 52.4199714]]
ROOF = 12.3


def draw(h):
    s = h.site(101.3)
    part = h.part

    def closed(r):
        return r + [r[0]]

    def clip(ring, lo, hi):
        """The piece of a ring between two values of `along`."""
        pts = [s.of(p) for p in ring]
        for bound, keep in ((lo, lambda a: a >= lo), (hi, lambda a: a <= hi)):
            if bound is None:
                continue
            res = []
            for i, c in enumerate(pts):
                p = pts[i - 1]
                if keep(c[0]) != keep(p[0]):
                    t = (bound - p[0]) / (c[0] - p[0])
                    res.append((bound, p[1] + t * (c[1] - p[1])))
                if keep(c[0]):
                    res.append(c)
            pts = res
        return s.ring(pts)

    p = []
    # The bar, in four pieces at the roof joints: west head, west wing, hall with its fins, east head (the office end).
    for lo, hi in ((None, -165.4), (-165.4, -134.4), (-134.4, -22.8), (-22.8, None)):
        p.append(part(clip(MAIN, lo, hi), 0, ROOF))
    # On the roof: the plant room at the step, two small boxes, and the stack.
    p.append(part(closed(PLANT), 0, 14.5))
    p.append(part(closed(BOX_HALL), 0, 13.3))
    p.append(part(closed(BOX_WEST), 0, 13.3))
    p.append(part(closed(STACK), 0, 24.8))
    # The low canopy along the north side of the east head.
    p.append(part(closed(CANOPY), 0, 2.8))
    # Its mark, seen from the north (west on the right): the bar, its fins between the office heads, the stack.
    mark = ['.......#...',
            '.......#...',
            '.......#...',
            '###########',
            '##.#.#.####',
            '##.#.#.####',
            '##.#.#.####',
            '###########']
    # From the land side, looking south-south-east at the finned north front and the lettered step.
    return {'o': [OUTLINE], 'p': p, 'v': 165, 'g': mark}
