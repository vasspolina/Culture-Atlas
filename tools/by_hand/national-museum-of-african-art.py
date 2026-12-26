"""National Museum of African Art, 950 Independence Avenue SW, Washington (Shepley Bulfinch Richardson and Abbott, 1987).

Most of the museum lies underground, below the Haupt Garden; what stands is one granite pavilion under six copper domes,
the pair to the Sackler pavilion across the garden. The footprint (28.5 by 19.7 m) is OpenStreetMap's, the domes' width
and spacing are measured from an aerial photograph (Esri World Imagery), and heights are estimated from the west front
in "National Museum of African Art, 2019.jpg" on Wikimedia Commons, scaled by the bay width; "NMAfA Pavilion Viewed from
the top of Smithsonian Institution Building.jpg" shows the roof. The low skylight on the avenue is left out.
`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 38.888, -77.0255)
    part, box = h.part, s.box
    w, e, n, t = -14.7, 13.8, -6.0, 13.7
    p = [part(box(w, e, n, t), 0, 6.4), part(box(w + 0.5, e - 0.5, n + 0.5, t - 0.5), 6.4, 7.6),
         part(box(w + 0.1, e - 0.1, n + 0.1, t - 0.1), 6.7, 7.3)]
    # The piers between the bays, each with a stone ball on top.
    a = [w, w + 9.5, e - 9.5, e]
    o = [n, (n + t) / 2, t]
    for i, x in enumerate(a):
        for j, y in enumerate(o):
            if i in (1, 2) and j == 1:
                continue
            cx = min(max(x, w + 0.4), e - 0.4)
            cy = min(max(y, n + 0.4), t - 0.4)
            p.append(part(box(cx - 0.55, cx + 0.55, cy - 0.55, cy + 0.55), 0, 8.1))
            p.append(part(s.circle(cx, cy, 0.4, 10), 8.1, 8.9, 0.4, 'dome'))
    # Six domes, three by two, each on a low curb.
    for i in (-9.2, 0, 9.2):
        for j in (-4.7, 4.7):
            x, y = (w + e) / 2 + i, (n + t) / 2 + j
            p.append(part(box(x - 4.2, x + 4.2, y - 4.2, y + 4.2), 7.6, 7.9))
            p.append(part(s.circle(x, y, 3.8, 24), 7.9, 11.0, 2.7, 'dome'))
    # The garden front: two domes and the round window over the door.
    mark = ['..##...##..',
            '.####.####.',
            '###########',
            '#.........#',
            '#..#...#..#',
            '#.#.#.#.#.#',
            '#..#...#..#',
            '#.........#',
            '#......#..#',
            '###########']
    return {'o': [box(w, e, n, t)], 'p': p, 'v': 90, 'g': mark}
