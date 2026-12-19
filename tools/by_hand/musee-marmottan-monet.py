"""Musée Marmottan Monet, 2 rue Louis-Boilly, Paris 16e (a hunting lodge of the Duc de Valmy, bought by Jules
Marmottan in 1882 and enlarged by his son Paul; a museum since 1934).

The footprint is OpenStreetMap's way 83422713 (building=civic, traced from the cadastre), the one building on the
museum's named site (way 83422695): an L of a wing along rue Louis-Boilly and the main house along avenue Raphaël,
facing the Jardin du Ranelagh. The massing is from photographs on Wikimedia Commons: "Musée Marmottan.JPG", "Musée
Marmottan Monet neige.JPG" and "Musée Marmottan Monet, Paris, from street.jpg" (the corner from rue Louis-Boilly),
the two "Paris XVI (FR75) - 2026-07-11" views (the south front square on) and "Paris 16e Musée Marmottan 251.jpg"
(the avenue Raphaël front). From west to east along rue Louis-Boilly: a long low wing of one tall storey, the
entrance arch, a two-storey wing of three bays with its tall chimney, a round two-storey bow in the angle, and the
end of the main house: two storeys under a balustrade and a slate mansard with dormers, eight bays long on avenue
Raphaël, with a lower two-storey end to the north. The cadastre also shows a curved bay on the garden side of the
two-storey wing. No heights are published: all are estimates from the photographs (storeys of about 5.5 and 5 m,
main cornice about 13 m, mansard to about 17 m, the wing and bow about 12.5 m, the low wing about 7.5 m). The
underground Monet gallery under the garden is not drawn.

`along` runs up avenue Raphaël (bearing 18.5, north-north-east) and `out` runs square to it toward the avenue
(east-south-east); the rue Louis-Boilly front is at along = -21.5, the avenue Raphaël front at out = 26.6.
"""


def draw(h):
    s = h.site(18.5)
    part = h.part
    p = []
    # The low wing along rue Louis-Boilly, west of the entrance (cadastre's line, with its small steps at the west end);
    # its low roof hardly shows above the cornice, so it is drawn flat.
    low = s.ring([(-21.1, -21.4), (-16.2, -21.2), (-16.0, -23.6), (-15.0, -23.6), (-14.9, -24.6), (-14.3, -24.6),
                  (-14.2, -25.2), (-9.0, -25.1), (-8.9, -18.5), (-10.7, -18.5), (-10.9, -14.8), (-10.0, -14.7),
                  (-10.1, 2.2), (-21.5, 2.2)])
    p.append(part(low, 0, 7.6))
    # The two-storey wing: the entrance arch and three bays, a low roof behind its cornice.
    p.append(part(s.box(-21.6, -10.0, 2.2, 15.8), 0, 12.6, 1.2, 'hipped'))
    # Its curved bay on the garden side, as the cadastre draws it.
    bay = s.ring([(-10.0, 2.2), (-9.9, 6.8), (-9.2, 7.3), (-8.0, 6.6), (-6.6, 6.4), (-5.6, 6.6), (-4.5, 7.4),
                  (-3.9, 8.3), (-3.6, 9.7), (-4.0, 11.1), (-4.6, 11.8), (-4.9, 12.9), (-10.0, 12.9)])
    p.append(part(bay, 0, 11.8))
    # The tall chimney stack between the wing and the bow.
    p.append(part(s.box(-13.6, -11.8, 13.2, 15.0), 0, 16.6))
    # The round bow in the angle, with its low leaded cap.
    p.append(part(s.circle(-16.2, 18.3, 3.4, 24), 0, 13.4, 0.9, 'dome'))
    # The main house on avenue Raphaël: two storeys to the balustrade, then the slate mansard with its dormers.
    p.append(part(s.box(-14.4, 10.0, 12.9, 26.6), 0, 17.2, 4.0, 'mansard'))
    # Its lower north end: two storeys and a low roof, no attic.
    p.append(part(s.box(10.0, 14.4, 12.9, 26.4), 0, 11.4, 1.4, 'hipped'))
    # The ground the building covers: OpenStreetMap's outline (way 83422713), in along/out.
    outline = [(-4.9, 12.2), (-4.0, 11.1), (-3.6, 9.7), (-3.9, 8.3), (-4.5, 7.4), (-5.6, 6.6), (-6.6, 6.4), (-8.0, 6.6),
               (-9.2, 7.3), (-9.9, 6.8), (-9.9, 2.2), (-10.1, 2.2), (-10.0, -14.7), (-10.9, -14.8), (-10.7, -18.5),
               (-8.9, -18.5), (-9.0, -25.1), (-14.2, -25.2), (-14.3, -24.6), (-14.9, -24.6), (-15.0, -23.6),
               (-16.0, -23.6), (-16.2, -21.2), (-21.1, -21.4), (-21.5, -0.4), (-21.7, 15.7), (-19.1, 15.8),
               (-19.1, 16.2), (-19.7, 17.5), (-19.6, 18.8), (-18.9, 20.0), (-17.8, 20.8), (-16.6, 21.0), (-15.3, 20.7),
               (-14.4, 20.7), (-14.4, 26.4), (-0.9, 26.6), (10.0, 26.7), (10.0, 26.3), (14.4, 26.3), (14.4, 13.8),
               (14.0, 12.9), (10.3, 13.0), (10.3, 12.6), (-0.4, 12.6), (-0.4, 12.9), (-3.9, 12.9), (-4.9, 12.2)]
    o = s.ring(outline[:-1])
    # Its mark: the rue Louis-Boilly front, low wing, two-storey wing with its chimney, the bow's cap, the mansard.
    mark = ['....#....#.',
            '....#.#.###',
            '..#########',
            '..#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen as in the photographs, from the corner of rue Louis-Boilly and avenue Raphaël: the camera looks
    # north-north-west, at the south front and the bow, with the avenue front running away to the right.
    return {'o': [o], 'p': p, 'v': 340, 'g': mark}
