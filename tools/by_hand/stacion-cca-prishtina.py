"""Stacion - Center for Contemporary Art Prishtina, Henrik Bariç 23, Pristina: the Stone House (Shtëpia e Gurit).

By the organisation rule the record is drawn as the building it occupies. Stacion (founded 2006) names two spaces: the
Stone House, its main working space since 2006, and a former Boxing Club (opened 2014, temporary shows). The record's
pin, OpenStreetMap's name tag (way 679772229, 'Stacion - Center for Contemporary Art Prishtina') and Stacion's own
address (the courtyard of the Ethnographic Museum) all point to the Stone House, so that is what is drawn; the Boxing
Club is not. The Stone House is a small 19th-century stone building from the old bazaar (sources call it the former
Havra synagogue or a smithy), taken down with numbered stones and rebuilt in 1960 in the entrance court of the Emin
Gjiku complex, now the Ethnological Museum; the Museum of Kosovo owns it.

Sources: OpenStreetMap way 679772229 (outline, about 8.8 by 6.4 m) and the walls and gate of the entrance court;
stacion.org/en/Spaces; Wikipedia, 'Ethnological Museum, Pristina' (the relocated building in the entrance court is
rented to Stacion); oralhistorykosovo.org, 'The Stone House - Synagogue' (the move in 1960); Esri World Imagery at
zoom 18 (a single brown hipped tile roof over the whole outline, a modest shadow). No photograph of its walls was seen.
Published: the outline (OSM). Estimated: one storey, eaves 4 m, a hipped roof 2.5 m high (6.5 m in all), from the
roof seen from above and the shadow.

`along` runs NNE (bearing 37) along the north-west wall, which faces Zija Prishtina street, from the west corner; `out`
runs SSE into the court. The camera looks along 127, at the street wall.
"""

RING = [[21.1675658, 42.6682945], [21.1676302, 42.6683576], [21.1676928, 42.6683231], [21.1676424, 42.6682737],
        [21.1676284, 42.66826], [21.1675658, 42.6682945]]


def draw(h):
    s = h.site(37, RING[0][1], RING[0][0])
    return {
        'o': [RING],
        'p': [h.part(s.box(0, 8.8, 0, 6.4), 0, 6.5, 2.5, 'hipped')],
        'v': 127,
        'g': [
            '...........',
            '...........',
            '...#####...',
            '..#######..',
            '.#########.',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '..##...##..',
            '..##...##..',
            '..#######..',
        ],
    }
