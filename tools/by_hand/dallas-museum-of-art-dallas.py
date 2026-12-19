"""Dallas Museum of Art, 1717 North Harwood Street (Edward Larrabee Barnes with John M. Y. Lee, opened January 1984;
added to in stages over the following decade).

A low complex of flat-roofed Indiana limestone blocks between Ross Avenue (southeast), Harwood Street (northeast),
Woodall Rodgers Freeway (northwest) and St Paul Street (southwest), on the downtown grid, which runs at 45 degrees.
Sources: OpenStreetMap's relation 6942581 (its parts and three courts, which fit the roofs in the Esri aerial closely),
the aerial itself (skylight bands, courts, the barrel vault's ridge, the raised box on the northeast block), and the
Wikimedia Commons photographs "Dallas Museum of Art July 2015 13.jpg" (the Ross Avenue front, with Mark di Suvero's red
"Ave" on the plaza and the vault's top showing behind), "Entrance of Dallas Museum - Mar 3, 2009.jpg" (the vault's
semicircular end over the Harwood entrance canopy) and "Dallas Museum of Art July 2015 01.jpg" (the square entrance
tower on the north side, about twice the height of the wall beside it).
Published: the barrel vault is 40 ft (12.2 m) high inside (Christian Science Monitor and D Magazine, 1984). Estimated
from the photographs: the Ross Avenue block 12 m; the vault's walls 8.5 m and its top 15 m; the gallery blocks 11 to
12 m with skylight lanterns 1.5 m above; the north tower 22 m. The plan is OpenStreetMap's, in this frame.
The 2023 Nieto Sobejano redesign had not changed the building in the aerial; this is the Barnes building as it stands.
`along` runs northeast, with Ross Avenue and with the vault's axis; `out` runs southeast, towards Ross Avenue; the
origin is the pin, at the vault's northeast end.
"""


def draw(h):
    s = h.site(45)
    part = h.part
    p = []

    def framed(a0, a1, o0, o1, c, base, top):
        """A block round a square court c = (a0, a1, o0, o1): four boxes."""
        ca0, ca1, co0, co1 = c
        return [part(s.box(a0, a1, o0, co0), base, top), part(s.box(a0, a1, co1, o1), base, top),
                part(s.box(a0, ca0, co0, co1), base, top), part(s.box(ca1, a1, co0, co1), base, top)]

    # The north block along the freeway, round its court, and the square entrance tower that stands out from it.
    p += framed(-60.7, 38.9, -141.0, -102.5, (-36.6, -25.6, -129.0, -118.0), 0, 12.0)
    p.append(part(s.box(-8.0, 7.0, -152.5, -141.0), 0, 22.0))
    # The middle gallery block round the second court, with its skylight bands.
    p += framed(-60.7, 5.7, -102.5, -70.0, (-36.8, -26.3, -92.6, -81.7), 0, 11.0)
    p.append(part(s.box(-50.0, -15.0, -102.0, -100.5), 11.0, 12.5))
    p.append(part(s.box(-19.0, -17.5, -97.0, -73.0), 11.0, 12.5))
    p.append(part(s.box(-60.0, -58.5, -100.0, -72.0), 11.0, 12.5))
    p.append(part(s.box(-61.7, -49.7, -70.0, -52.0), 0, 8.0))
    # The skylit square block round the third court, its lantern a square frame.
    p += framed(-49.8, 0.0, -69.9, -34.5, (-25.8, -15.1, -52.0, -43.9), 0, 11.0)
    for a0, a1, o0, o1 in ((-49.0, -6.0, -67.0, -65.5), (-49.0, -6.0, -37.5, -36.0),
                           (-49.0, -47.5, -65.5, -37.5), (-7.5, -6.0, -65.5, -37.5)):
        p.append(part(s.box(a0, a1, o0, o1), 11.0, 12.5))
    # The northeast block on Harwood Street and the raised box on its roof.
    p.append(part(s.box(0.0, 38.8, -69.9, -34.3), 0, 10.0))
    p.append(part(s.box(13.5, 25.5, -62.0, -45.0), 10.0, 13.0))
    # The low range between the galleries and the vault.
    p.append(part(s.box(-39.3, 5.2, -35.0, -24.0), 0, 6.0))
    # The barrel vault: limestone walls and a round roof along its axis, its end over the Harwood entrance.
    vault = s.ring([(4.9, -9.5), (-39.0, -10.1), (-38.7, -24.5), (5.1, -23.9)])
    p.append(part(vault, 0, 15.0, 6.5, 'round'))
    # The low concourse under the trees between the vault and the Ross Avenue block.
    yellow = s.ring([(-39.0, -10.1), (-39.0, -0.8), (4.8, -0.3), (4.9, -9.5)])
    p.append(part(yellow, 0, 4.5))
    # The Ross Avenue block, its plain front to the plaza.
    ross = s.ring([(-3.3, 34.8), (-3.1, 23.8), (-5.2, 23.7), (-5.1, 11.7), (-3.5, 11.8), (-3.3, -0.4), (38.6, 0.1),
                   (38.2, 35.2)])
    p.append(part(ross, 0, 12.0))
    # The ground it covers: OpenStreetMap's outer ring of the galleries, and the vault, concourse and Ross block.
    main = s.ring([(38.9, -140.6), (38.3, -102.5), (5.8, -102.4), (5.7, -69.9), (38.8, -69.5), (38.4, -34.3),
                   (5.2, -35.0), (-49.8, -35.4), (-49.6, -51.8), (-61.7, -52.0), (-60.7, -140.4), (-8.0, -141.0),
                   (-8.0, -152.5), (7.0, -152.5), (7.0, -140.8)])
    rest = s.ring([(5.2, -35.0), (5.1, -0.3), (38.6, 0.1), (38.2, 35.2), (-3.3, 34.8), (-3.3, -0.6), (-39.0, -0.8),
                   (-39.3, -35.2)])
    # Its mark: the long low galleries, the vault's hump and the entrance tower.
    mark = ['##.........',
            '##.........',
            '##...###...',
            '##.#######.',
            '###########',
            '###########',
            '###########']
    # Seen from the Ross Avenue plaza: the camera looks northwest at the Ross block with the vault beside it.
    return {'o': [main, rest], 'p': p, 'v': 315, 'g': mark}
