"""Ilmin Museum of Art, Sejong-daero 152, Gwanghwamun, Seoul: the former Dong-A Ilbo building (1926; extended south in
1952 and raised by two storeys in 1968; museum since 1996, refitted 2000-2002 by Ahn Young-bae, who added a glass wall
on its south side matching the Dong-A Media Center of 1999 behind it).

Sources: three Wikimedia Commons photographs, "Ilmin Museum of Art.jpg" (the west front, square on, 2005), "Seoul centre
081.JPG" (from the north-west across the intersection, showing the north end and the rooftop screen) and "구 동아일보
사옥 (the Old Dong-A Ilbo Company Office).jpg" (looking up at the entrance bay); the Korean Wikipedia article (three
storeys at first, six now, a link along the right side to the 1999 Media Center, a screen and signs on the roof); a Seoul
city article (symmetric three-storey block round a central door, the south part added in 1952, two storeys added in
1968); OpenStreetMap's footprint (way 141779172, "일민미술관", five levels), which matches the photographs: a slab
33.5 m along the avenue and 13 m deep, four windows wide at its north end, with the glass part at its south-west corner.
Published: the dates and storey counts. Estimated from the photographs: the cornice at 20 m (the front is 33.5 m wide and
about 0.59 of that high), the entrance bay 3.8 m wide and slightly proud and taller, the glazed sixth storey set back to
24 m, and the screen on the roof about 14 m wide, from 24 to 35 m. The 1926 door sits a third of the way from the north
end, so the 1952 addition is the south 8.7 m of the masonry.

`along` runs north up Sejong-daero, `out` runs east, away from the avenue; both are metres from the pin, which stands
inside the building. The west front is at out = -6.6.
"""


def draw(h):
    s = h.site(0, 37.569851, 126.977606)
    part = h.part
    p = []
    # The masonry block: five storeys of tiled stone, the 1926 three-storey building raised in 1968, with its 1952 south part.
    p.append(part(s.box(-16.8, 16.7, -6.6, 6.7), 0, 20.0))
    # The entrance bay: a shallow projecting bay over the door, its parapet a little above the cornice.
    p.append(part(s.box(2.4, 6.2, -7.4, -5.0), 0, 20.8))
    # The glass wall at the south end (2000-2002), the link toward the Dong-A Media Center, on OpenStreetMap's notch.
    p.append(part(s.ring([(-16.8, -3.7), (-16.8, 6.7), (-21.5, 6.7), (-21.5, 2.8), (-18.4, -3.7)]), 0, 20.6))
    # The sixth storey: glazed, set back behind the parapet.
    p.append(part(s.box(-15.3, 15.2, -5.0, 6.0), 20.0, 24.0))
    # The electronic screen on the roof over the north half, facing the avenue and the Gwanghwamun intersection.
    p.append(part(s.box(1.0, 15.0, 0.0, 3.0), 24.0, 35.0))
    # The ground, as OpenStreetMap outlines it.
    outline = [[126.9775307, 37.5700006], [126.9776812, 37.5700009], [126.977682, 37.5696581], [126.9776378, 37.569658],
               [126.9775639, 37.5696855], [126.9775639, 37.5697004], [126.9775315, 37.5697003], [126.9775307, 37.5700006]]
    # Its mark: the west front, five storeys of windows, the door a third of the way along, the screen over the north half.
    mark = ['#####......',
            '#####......',
            '#####......',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '####.######']
    # Seen from Sejong-daero, as in the photographs: the camera looks east at the west front.
    return {'o': [outline], 'p': p, 'v': 90, 'g': mark}
