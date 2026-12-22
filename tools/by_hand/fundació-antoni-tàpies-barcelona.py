"""Fundacio Antoni Tapies (Museu Tapies), Barcelona: the former Editorial Montaner i Simon at Carrer d'Arago 255
(Lluis Domenech i Montaner, 1880 to 1886; made a museum by Roser Amado and Lluis Domenech i Girbau, 1987 to 1990;
renovated by Inaki Abalos and Renata Sentkiewicz, 2008 to 2010). On the roof stands Tapies's wire sculpture
"Nuvol i cadira" (Cloud and chair, 1990).

The footprint is OpenStreetMap's (way 249404907, "Editorial Montaner i Simon"): 24 m on Carrer d'Arago and about
45 m deep into the block, which fits the plot area that Catalan Wikipedia publishes (1,078 m2 over two lots). It
maps the building as one flat block. Catalan Wikipedia ("Edifici Montaner i Simon") describes three parts: a front
block of three storeys (semi-basement, ground floor, first floor) with a flat roof, the industrial nave behind it
once lit by a skylight, and a lower third block in the interior of the block. The heights come from the face-on
photograph of the facade on Wikimedia Commons ("Museu Tapies.jpg") and a detail of the brickwork ("Fundacio Antoni
Tapies, Barcelona 05.jpg"); no source publishes a height. Estimates:
- the brick front block: parapet at about 14 m (a 7 m arcaded ground floor, then the first floor and balustrade);
- the raised central bay of the facade: about 17 m;
- the nave behind: about 11 m, with a low glazed ridge to 13.5 m (not seen in any photograph; a guess);
- the rear block in the courtyard of the block: about 6 m (a guess);
- "Nuvol i cadira": a tangle of tube about 20 m wide that rises to about 25.5 m, held up by five dark masts set back
  from the parapet. It is drawn as a floating flattened cloud on the masts; the chair inside it is too small to draw.
`along` runs north-east along Carrer d'Arago (the facade runs from along = -11.6 to 12.5 at out = 14.6); `out` runs
south-east, towards the street, so the rear of the plot lies near out = -30.
"""
import math


def draw(h):
    s = h.site(45, 41.3916216, 2.1636636)    # OpenStreetMap's museum node, inside the front block
    part = h.part

    def left(o):     # the north-west party wall, as OpenStreetMap maps it
        return -11.6 + (14.6 - o) * 1.4 / 44.0

    def right(o):    # the south-east party wall
        return 12.5 + (14.6 - o) * 1.4 / 31.7 if o > -17.1 else 13.9 + (-17.1 - o) * 0.6 / 14.6

    def band(o0, o1):
        return s.ring([(left(o0), o0), (right(o0), o0), (right(o1), o1), (left(o1), o1)])

    outline = s.ring([(12.5, 14.6), (-11.6, 14.6), (-11.1, -2.8), (-10.6, -16.1), (-10.2, -29.4), (14.5, -31.7),
                      (13.9, -17.1)])
    p = [
        part(band(14.6, 2.6), 0, 14),                     # brick front block on Arago
        part(s.box(-2.0, 3.3, 13.0, 14.6), 0, 17),        # the raised central bay
        part(band(2.6, -17.1), 0, 11),                    # the old printing nave
        part(s.box(-8.0, 11.0, 0.0, -15.0), 11, 13.5, 2.5, 'gabled'),   # its glazed ridge
        part(band(-17.1, -30.5), 0, 6),                   # rear block in the courtyard of the block
    ]
    for a in (-6.0, -2.5, 1.0, 4.5, 8.0):                 # the sculpture's masts, set back from the parapet
        p.append(part(s.box(a - 0.3, a + 0.3, 8.7, 9.3), 14, 25.5))
    cloud = [(1.0 + 10.0 * math.cos(2 * math.pi * i / 24), 8.5 + 4.0 * math.sin(2 * math.pi * i / 24)) for i in range(24)]
    p.append(part(s.ring(cloud), 19, 24, 4, 'round'))    # the cloud, floating on the masts

    g = ['..#.#.#.#..',
         '.#########.',
         '##.#.#.#.##',
         '.#########.',
         '..#.#.#.#..',
         '....###....',
         '###########',
         '#.#.###.#.#',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 315, 'g': g}
