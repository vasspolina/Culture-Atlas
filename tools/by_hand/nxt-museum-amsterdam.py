"""Nxt Museum, Asterweg 22, Amsterdam-Noord: a museum for new media art, opened in 2020 in a former TV and recording studio.

The building is a plain black industrial box from about 1990 (BAG pand 0363100012134051, start date 1990), on the
east side of the Asterweg, next to Eye's Collection Centre. No architect is named in the sources. OpenStreetMap
puts the museum's node inside this building, and its outline is the BAG outline used here. Press pages call it a
black building with about 1,400 m2 of exhibition floor (The Low Countries; Dutch Design Daily); none gives
dimensions or heights.

Sources: plan and heights come from 3DBAG (LoD 2.2 roof, from the AHN point cloud; ground at NAP -0.71 m). It shows
two flat roofs, measured rather than published: the main hall, about 31 by 44 m, at 11.0 m, and a lower block along
the street and round the south-west corner at 8.6 m. A PDOK aerial photograph (2025 orthophoto) shows the same
split: a large flat roof behind a lower, darker strip along the Asterweg. No street photograph of the outside was
found, so the black, windowless look comes only from the press descriptions; nothing on the facades is drawn.

`along` runs along the Asterweg front, north-north-west (bearing 343); `out` runs east-north-east, away from the
street. The street front is at out -3.5 to -7.2; the hall lies at out 8 to 52. The pin (the OSM museum node) is on
the lower front block, near the entrance.
"""

HALL = [(14.1, 8.4), (-17.3, 8.0), (-17.7, 52.2), (12.6, 52.5)]
FRONT = [(14.1, -3.2), (-2.2, -3.5), (-2.1, -7.0), (-9.4, -7.1), (-9.4, -3.7), (-20.3, -3.5), (-20.4, 7.9),
         (-17.3, 8.0), (14.1, 8.4)]
OUTLINE = [(12.8, 52.0), (-17.6, 52.0), (-17.4, 8.4), (-20.5, 8.4), (-20.5, -3.9), (-9.7, -3.9), (-9.7, -7.2),
           (-2.3, -7.2), (-2.3, -3.8), (13.8, -3.8), (13.9, 6.5), (14.0, 8.3), (13.0, 8.4)]


def draw(h):
    s = h.site(343)
    P = h.part
    return {
        'o': [s.ring(OUTLINE)],
        'p': [
            P(s.ring(HALL), 0, 11.0),
            P(s.ring(FRONT), 0, 8.6),
        ],
        'v': 73,
        'g': [
            '...........',
            '...........',
            '...........',
            '.#########.',
            '.#########.',
            '###########',
            '#.........#',
            '#.........#',
            '#.........#',
            '###########',
            '...........',
        ],
    }
