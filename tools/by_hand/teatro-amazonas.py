"""Teatro Amazonas, Manaus (Gabinete Portugues de Engenharia e Arquitetura, Lisbon; Celestial Sacardim; 1884 to 1896).

OpenStreetMap maps the theatre as one flat block (way 794449274, no heights), so it is drawn here from photographs and
the aerial view. Sources: Esri World Imagery at zoom 19 (the hipped roof, the dome's place and width, the cross gable of
the frontispiece, the terrace at the front and the landing on the south side); Wikimedia Commons photographs of the
east front from the Largo de Sao Sebastiao ("Largo de Sao Sebastiao, Manaus, Brazil 01.jpg"), from the northeast at
night and from above at sunset ("Vista noturna Teatro Amazonas horizontal.jpg", "TEATRO AMAZONAS 02.jpg"), and of the
long side over its stone base ("Teatro Amazonas - Manaus - 20240210115334.jpg"); the Portuguese Wikipedia article.
Published: three storeys; a cast-iron dome on the roof covered with about 36,000 glazed ceramic scales in green, yellow
and blue; a fly space 14 m high over the stage. Estimated: everything in metres. The footprint is OpenStreetMap's (about
61 by 31 m, the front bump the terrace before the loggia), which the aerial view confirms once its lean is allowed for;
the dome stands over the middle of the main block, on its axis, about 19 m across at the lip. Heights come from storey
and bay counts in the photographs: a stone base about 3.5 m high carrying a terrace with balustrades; the cornice about
17 m above it (20.5 m above the street); a hipped roof of about 6.5 m; the frontispiece of five bays with its arched
pediment rising about 4.5 m above the cornice; the drum with its painted band and its ring of windows to about 30 m, the
tiled dome to about 39 m, the lantern and the spike to 43.5 m.
`along` runs east, from the stage end at the back to the main front on the Largo de Sao Sebastiao; `out` runs south.
The main block stands from along = -34 to 26.7 and from out = -16.8 to 14.2; the pin is on it, beside the dome.
"""


def draw(h):
    s = h.site(92.5, -3.13028, -60.02341)
    part = h.part
    c = -1.3                       # the building's axis, in out
    da, do = -3.6, c               # the dome's middle
    p = []
    # The stone base and its terrace: round the whole block, wider at the front (the terrace before the loggia, reached
    # by the curved stairs) and at the middle of the south side (the landing of the double stair).
    base = [(-36, c - 17.5), (28.7, c - 17.5), (28.7, c - 11), (35.5, c - 11), (35.5, c + 11), (28.7, c + 11),
            (28.7, c + 17.5), (11.5, c + 17.5), (11.5, c + 21), (-18.5, c + 21), (-18.5, c + 17.5), (-36, c + 17.5)]
    p.append(part(s.ring(base), 0, 3.5))
    # The main block: three storeys to the cornice, under one hipped roof.
    p.append(part(s.box(-34.0, 26.7, c - 15.5, c + 15.5), 0, 27.0, 6.5, 'hipped'))
    # The frontispiece on the Largo: five bays of arcade and two-storey loggia, its arched pediment and the roof behind it.
    p.append(part(s.box(14.0, 32.5, c - 8.2, c + 8.2), 0, 25.0, 4.5, 'round'))
    # The dome: the drum (the painted band, then the ring of windows), the lip, the tiled dome, the lantern and its spike.
    p.append(part(s.circle(da, do, 9.0), 21.0, 28.0))
    p.append(part(s.circle(da, do, 9.2), 28.0, 30.0))
    p.append(part(s.circle(da, do, 9.7), 30.0, 30.6))
    p.append(part(s.circle(da, do, 9.3), 30.6, 39.3, 8.7, 'dome'))
    p.append(part(s.circle(da, do, 1.3, 16), 39.3, 41.3, 0.8, 'dome'))
    p.append(part(s.circle(da, do, 0.35, 12), 41.3, 43.5, 2.2, 'cone'))
    # The ground it covers: the stone base.
    o = s.ring(base)
    # Its mark: the east front, the arched pediment over the colonnade and the arcade, the dome rising behind.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '..#######..',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    # Seen from the Largo de Sao Sebastiao: the camera looks west at the main front.
    return {'o': [o], 'p': p, 'v': 272, 'g': mark}
