"""Karakoy Palas, Kemeralti Caddesi 4, Karakoy (Giulio Mongeri, 1920; built as an office block, a Halkbank branch
until April 2026; bought by Baykar for the KUME foundation and opened as its art centre on 25 April 2026). The bank
has left and the foundation takes the whole block, so the whole building is drawn.

A five-storey block of the First National Architecture style on the east side of Kemeralti Caddesi, where the tram
runs. Only its west front, to the street, is free; the other sides stand against neighbours (a narrow modern tower
to the north, a white block with a rounded corner to the south). The front has eight bays: a tall arcade of round
arches on the ground floor, four storeys above with a bay window rising through floors 1 to 3 in the second bay
from the north, balconies on the third floor, a deep cornice, then the later fifth storey as an attic with small
windows, a curved gable over the bay-window bay, and a set-back roof storey with railings.

Sources: the Wikimedia Commons photographs "Karakoy Palas.JPG", "20251031 Karakoy Palas.jpg" and "Karakoy PALAS 1.jpg"
(the street front, from the tram side); Esri satellite imagery (the roof over the two mapped pieces, between the
tower and the round-cornered block); OpenStreetMap node 3132606948 (Karakoy Palas, wikidata Q21278766) and the two
untagged building ways 1365676342 and 1365676343 behind it, which together make the 37 m front the photographs show;
Kure Ansiklopedi (four storeys, a fifth added later; only the west front exposed). Published: the architect, the date,
the storey count. Estimated from the photographs (eight bays over about 37 m): arcade 8.5 m, main cornice 21 m,
attic 24 m, curved gable 26 m, roof storey 26.8 m. The depth and the back are taken from the mapped outline at full
height; the roof storey's depth is a guess.

`along` runs north (bearing 0) along the street front from the mapped south-west corner; `out` runs east, from the
front (out = 0) into the block. The pin stands on the building, 17 m behind the front.
"""

ARCADE = 8.5
CORNICE = 21.0
ATTIC = 24.0
GABLE = 26.0
ROOFTOP = 26.8


def draw(h):
    s = h.site(0, 41.0230348, 28.9753391)
    part = h.part
    outline = [[28.9753391, 41.0230348], [28.9753243, 41.0232007], [28.9753391, 41.0233839], [28.9755724, 41.0234375],
               [28.9756261, 41.0232817], [28.9756381, 41.0232776], [28.975673, 41.02314], [28.9756046, 41.0231147],
               [28.9756086, 41.0230996], [28.9753391, 41.0230348]]
    p = []
    # The block, to the main cornice, on the mapped outline.
    p.append(part(outline, 0, CORNICE))
    def front(a):
        """out of the street front at `along` (the mapped front bends back 1.2 m at its middle)."""
        return -1.2 * (a / 18.5 if a < 18.5 else (38.9 - a) / 20.4)

    def band(o0, o1):
        return s.ring([(0, o0), (18.5, o0 - 1.2), (38.9, o0), (38.9, o1), (18.5, o1 - 1.2), (0, o1)])

    # Plinth and the belt over the arcade, on the street front.
    p.append(part(band(-0.5, 0.6), 0, 1.0))
    p.append(part(band(-0.5, 0.6), ARCADE - 0.5, ARCADE))
    # The bay window in the second bay from the north, floors 1 to 3.
    p.append(part(s.box(26.4, 30.4, front(28.4) - 1.1, front(28.4) + 0.3), ARCADE + 0.8, 19.0))
    # Third-floor balconies, one to each of the other bays.
    for a in (2.5, 7.3, 12.1, 16.9, 21.7, 35.9):
        o = front(a)
        p.append(part(s.box(a - 1.2, a + 1.2, o - 0.9, o + 0.1), 15.2, 16.2))
    # The deep main cornice.
    p.append(part(band(-0.9, 1.0), CORNICE - 0.4, CORNICE + 0.5))
    # The attic, the later fifth storey, set just back of the cornice, on the outline drawn in.
    attic = s.ring([(1.0, 0.8), (18.5, -0.4), (38.0, 0.8), (43.4, 19.0), (27.4, 23.2), (11.9, 26.6), (9.1, 21.4),
                    (7.6, 21.6)])
    p.append(part(attic, CORNICE, ATTIC))
    p.append(part(band(0.5, 1.2), ATTIC - 0.4, ATTIC))
    # The curved gable over the bay-window bay.
    p.append(part(s.box(25.6, 31.2, front(28.4) + 1.0, front(28.4) + 3.0), ATTIC, GABLE, 1.4, 'round'))
    # The set-back roof storey.
    p.append(part(s.box(7.0, 35.5, 4.0, 15.0), ATTIC, ROOFTOP))
    return {
        'o': [outline],
        'p': p,
        'v': 90,
        'g': [
            "......#....",
            "....#####..",
            "###########",
            "#.#.##.#.#.",
            "#.#.##.#.#.",
            "#.#.##.#.#.",
            "#.#.#.#.#.#",
            "###########",
            "#.#.#.#.#.#",
            "#.#.#.#.#.#",
            "###########",
        ],
    }
