"""Blanton Museum of Art, University of Texas at Austin, 200 East Martin Luther King Jr Boulevard (Kallmann McKinnell &
Wood, opened 2006; grounds and the twelve "petals" by Snohetta, opened May 2023).

The museum is two buildings facing each other across a plaza that opens south onto MLK Boulevard: the Mari and James
Michener Gallery Building on the east (the galleries; the record's pin stands in its skylit middle) and the Edgar A.
Smith Building on the west (entrance hall, shop, cafe, offices, classrooms). The record stands for the museum, so both
are drawn, with Snohetta's petal canopies in the plaza and the two beside the Gallery Building's south-east corner.
Ellsworth Kelly's "Austin" (2018), north of the plaza, is not drawn.

Sources: OpenStreetMap relation 20972967 "Blanton Museum of Art" (the Gallery Building's outline, 5 levels, no
height), way 126134749 "Edgar A. Smith Building" (2 levels) and the twelve petal shelters (ways 1528925710-19,
1569579210-11), all of which match the Esri World Imagery aerial to about 1 m; the outlines and petal centres are taken
from them. Photographs seen: Wikimedia Commons "Blanton Museum of Art Austin Texas 2023" (from MLK at Capitol Mall,
looking north into the plaza: Smith Building left with three storeys over an arcade and a low hipped tile roof, the
Gallery Building right with two tall storeys over an arcade, a hipped tile roof and a glazed lantern rising above it).
The aerial shows the Gallery Building's tile roof running round a large central skylit lantern, and the Smith
Building's hipped roof with a narrow skylight down its middle. Published: the petals stand about 40 ft (12.2 m; Azure,
Architectural Record); Gallery Building about 100,000 sq ft, Smith Building 56,000 sq ft (UT Austin). Estimated from
the photograph, scaled to the petals: Smith Building eaves 13 m, ridge 17 m; Gallery Building eaves 14 m, ridge 18.5 m,
lantern 20.5 m; petal stems and bowls.

Frame: h.site(0) at the pin: `along` runs north, `out` runs east, in metres. The rings are OpenStreetMap's [lon, lat].
"""

GALLERY = [[-97.7372341, 30.2806122], [-97.7370555, 30.2811296], [-97.7370055, 30.2812989], [-97.7377028, 30.2813511],
           [-97.7377714, 30.2813562], [-97.7378253, 30.2807885], [-97.7378286, 30.2807543], [-97.737775, 30.2807419],
           [-97.7372341, 30.2806122]]
SMITH = [[-97.738378, 30.2813999], [-97.7379832, 30.2813606], [-97.7381518, 30.2808284], [-97.7384274, 30.2808951],
         [-97.738378, 30.2813999]]
PETALS = [(-97.7379803, 30.2809953), (-97.7380524, 30.2809335), (-97.7379551, 30.2809114), (-97.7378854, 30.2809716),
          (-97.7378590, 30.2808886), (-97.7379300, 30.2808259), (-97.7380266, 30.2808510), (-97.7380963, 30.2807909),
          (-97.7380015, 30.2807669), (-97.7379056, 30.2807443), (-97.7371486, 30.2806604), (-97.7370489, 30.2806681)]


def draw(h):
    s = h.site(0)
    P = []
    # Gallery Building: two tall storeys over the arcade, hipped tile roof, the skylit lantern standing above it.
    P.append(h.part(GALLERY, 0, 18.5, 4.5, 'hipped'))
    # lantern over the central galleries, corners read off the aerial (north, east of the pin)
    P.append(h.part(s.ring([(28, -17), (25, 19), (-21, 12), (-16, -24)]), 14, 20.5))
    # Edgar A. Smith Building: three storeys over the arcade, low hipped tile roof.
    P.append(h.part(SMITH, 0, 17, 4, 'hipped'))
    # Snohetta's petals: a slender stem opening into a wide perforated bowl, about 12 m tall; heights vary a little.
    for i, (lon, lat) in enumerate(PETALS):
        a, o = s.of([lon, lat])
        top = 12.2 if i % 3 == 0 else (11.2 if i % 3 == 1 else 10.4)
        P.append(h.part(s.circle(a, o, 0.5, 10), 0, top - 4.5))
        P.append(h.part(s.circle(a, o, 2.2, 16), top - 4.5, top - 2.2))
        P.append(h.part(s.circle(a, o, 4.5, 20), top - 2.2, top))
    return {
        'o': [GALLERY, SMITH],
        'p': P,
        'v': 15,
        'g': ['...........',
              '..#.....#..',
              '.###...###.',
              '###.###.###',
              '###..#..###',
              '###..#..###',
              '#.#..#..#.#',
              '#.#..#..#.#',
              '###########'],
    }
