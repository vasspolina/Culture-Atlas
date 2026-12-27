"""M. K. Ciurlionis National Museum of Art, V. Putvinskio g. 55, Kaunas: the art museum's part of the museum building of
the 1930s by Vladimiras Dubeneckis, Karolis Reisonas and Kazimieras Krisciukaitis (autc.lt), which it shares with the
Vytautas the Great War Museum. Drawn: the ribbed rotunda with the entrance, the range along Putvinskio street with its
corner blocks, the two side wings, the east court under its glass roof, and the windowless gallery joined on the
north-west (an annexe of 1969, Visuotine lietuviu enciklopedija as quoted by a web search). Left out as the War
Museum's: the south front with its portico and corner blocks, the great hall, the Vytautas chapel, the tower and arcade.

The division. A. Novickas, "Desire of Vytautas the Great Museum" (in Lithuanian), Logos 81 (2014), p. 121: the wall at the back of the
Vytautas chapel divides the War Museum from the Museum of Culture (now the art museum); the chapel, between the two
courts, and the great hall south of them are the War Museum's; both courts belong to the Museum of Culture and are seen
only from it. The architects' ground-floor plan of 1931 (autc.lt object 800; the same sheet is Novickas's fig. 1) letters
the great hall and all the south rooms "Karo muziejus" (War Museum), and the long room in each side wing "Muziejus" and
"Miesto muziejus" (City Museum, which never moved in). The wings are ended here where those rooms end on the plan,
o = 36.5; the unlettered stairs beyond are left out. The plan is a design, and the cabinet divided the rooms in 1935 (the War Museum's own book, p. 37),
so the south ends of the two wings, and who holds their upper floors today, are the uncertain part of the line.

Sources for the form: OpenStreetMap way 87276786 for the plan; Flickr photographs: the rotunda from the north, two from a
drone, one straight down (the glazed roofs, the open west court, the glass over the east one), the south front square on,
and the north-west gallery with a person beside it; Esri World Imagery. No height is published. The wings (16.5 m) were
scaled on the south front by its mapped width of 65.7 m, good to about 1 m; the rotunda (18.2 m, its ribs 19.7 m) and the
north corner blocks (18.4 m) from the wings beside them, the gallery (8.5 m) from the person. The ground is drawn level;
the roof lights' heights are estimates.

`along` runs east with the building (bearing 92.8), `out` runs south; the record's pin is in the rotunda.
"""
import math


def draw(h):
    s = h.site(92.8)
    part, box = h.part, s.box
    p = []
    H = 16.5
    # The range along Putvinskio street, as far as the wall behind the War Museum's chapel, and the two side wings.
    p.append(part(box(-32.6, 30.8, .7, 10.0), 0, H))
    p.append(part(box(-32.6, -22.8, 10.0, 36.5), 0, H))
    p.append(part(box(20.0, 30.8, 10.0, 36.5), 0, H))
    # The east court under its glass pyramid; the west court is open and is left empty.
    p.append(part(box(4.6, 20.0, 10.0, 24.4), 0, H))
    p.append(part(box(4.6, 19.4, 10.4, 24.0), H, 19.2, 2.7, 'pyramidal'))
    # The two corner blocks on the street.
    for a0, a1 in ((-34.9, -22.6), (19.2, 31.0)):
        p.append(part(box(a0, a1, -2.8, 10.0), 0, 18.4))
    # The rotunda with its ribs, on a wider ground floor with the entrance.
    c, r = (-.7, 3.0), 10.6
    north = lambda rad: s.ring([(c[0] + rad * math.cos(math.radians(a)), c[1] + rad * math.sin(math.radians(a))) for a in range(180, 361, 10)]
                               + [(c[0] + rad, 10.0), (c[0] - rad, 10.0)])
    p.append(part(north(11.5), 0, 5.6))
    p.append(part(north(r), 5.6, 18.2))
    for i in range(18):
        t = math.radians(180 + 5 + i * 10)
        x, y = c[0] + 11.0 * math.cos(t), c[1] + 11.0 * math.sin(t)
        p.append(part(box(x - .4, x + .4, y - .4, y + .4), 5.6, 19.7))
    p.append(part(box(-4.2, 2.8, -10.2, -5.5), 0, 6.2))
    # Two roof lights along each side wing.
    for a0, a1 in ((-30.8, -25.2), (21.6, 27.2)):
        for o in (14.5, 25.7):
            p.append(part(box(a0, a1, o, o + 9.0), H, 18.2, 1.7, 'gabled'))
    # The windowless gallery on the north-west and the passage to it.
    g = s.ring([(-76.5, 1.7), (-76.5, -23.6), (-51.0, -23.6), (-51.0, 1.7)])
    p.append(part(g, 0, 8.5))
    p.append(part(box(-51.0, -32.5, -4.4, 1.5), 0, 4.6))
    body = s.ring([(-34.9, -2.8), (-22.6, -2.8), (-22.6, .7), (-11.9, .7)]
                  + [(-.7 + 11.5 * math.cos(math.radians(a)), 3.0 + 11.5 * math.sin(math.radians(a))) for a in range(200, 341, 10)]
                  + [(10.6, .7), (19.2, .7), (19.2, -2.8), (31.0, -2.8), (31.0, 10.0), (30.8, 10.0), (30.8, 36.5), (20.0, 36.5),
                     (20.0, 24.4), (4.6, 24.4), (4.6, 10.0), (-22.8, 10.0), (-22.8, 36.5), (-32.6, 36.5), (-32.6, 10.0), (-34.9, 10.0)])
    # The art museum's own side: the rotunda with its crown of ribs between low wings.
    mark = ['...#.#.#...',
            '..#######..',
            '..#.#.#.#..',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '#.#.###.#.#',
            '#####.#####']
    return {'o': [body, g], 'p': p, 'v': 160, 'g': mark}
