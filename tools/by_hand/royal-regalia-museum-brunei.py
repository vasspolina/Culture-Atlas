"""Royal Regalia Museum (Muzium Alat Kebesaran Diraja), Bandar Seri Begawan: opened in 1992 for the Sultan's silver
jubilee in the former Churchill Memorial building. A round hall under a gilt-patterned dome stands to the street, and
a fan of galleries wraps round the back of it through a little more than half a circle, ending in two blank walls.

The plan is OpenStreetMap's (way 45820311, named for the museum), checked on Esri World Imagery: the round hall is
38 m across, the dome 29 m, the fan 50 m in radius from the same centre, between bearings 143 and 347. The front comes
from photographs captioned as the museum (Alamy, Dreamstime, Shutterstock, a visitor's page at meyes.ch). Nothing is
published for the heights. They are scaled in two of the photographs from the dome's width: foot of the dome 17 m,
its top 25.5 m, the fan about 12 m where it meets the hall. Estimated: the step up to the outer part of the fan (13.5 m,
seen at the ends), the heights of the hall's three floors. The spire on the dome is left out, and so are the low
service buildings behind the fan, which the photographs do not show.

`along` runs out of the front (bearing 65.5, east-north-east, to the street), `out` runs to its right; both from the
centre of the dome. The pin is inside the round hall.
"""


def draw(h):
    s = h.site(65.5, 4.8928055 + 3.2 / 111320, 114.9412823 + 15.3 / 110915)
    p = []

    def round_(r, z0, z1, roof=0, shape=''):
        p.append(h.part(s.circle(0, 0, r, 48), z0, z1, roof, shape))

    # The fan of galleries behind: the inner ring and the higher outer one.
    p.append(h.part(s.arc(0, 0, 18, 31, 77.5, 281.5, 40), 0, 12))
    p.append(h.part(s.arc(0, 0, 31, 50, 77.5, 281.5, 40), 0, 13.5))
    # The round hall: glazed ground floor, the ring that shades it, two floors drawing in, the patterned band.
    round_(18.6, 0, 5.5)
    round_(21, 5.5, 7.4)
    round_(17.6, 7.4, 12)
    round_(16.6, 12, 15.2)
    round_(17.2, 15.2, 17)
    # The dome.
    round_(14.8, 17, 25.5, 8.5, 'dome')

    outline = [s.arc(0, 0, 0.5, 50, 77.5, 281.5, 40), s.circle(0, 0, 21, 48)]
    # The dome on its round hall, the fan's blank walls at either hand.
    mark = ['....###....',
            '..#######..',
            '.#########.',
            '.#########.',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    return {'o': outline, 'p': p, 'v': 245.5, 'g': mark}
