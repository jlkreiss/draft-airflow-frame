# Banc à un axe / One-axis bench

**Proposition non prototypée.** Deux transducteurs réversibles [Pro-Wave 400EP250](https://pro-wave.com.tw/english/products/ut/ep/40ep250.htm), nominalement 40 kHz, faces séparées de 300 mm sur un support rigide. Le document ne spécifie pas de carte électronique dédiée.

1. Générateur de salves et oscilloscope sur la même référence de masse : CH1 observe les bornes du transducteur émetteur ; CH2 lit le récepteur, en haute impédance. Démarrer avec une faible amplitude, mesurée aux bornes, sans décalage continu. Aucun raccordement de piezo directement à une broche de microcontrôleur.
2. Enregistrer les deux voies sur une même acquisition, déclenchée par CH1 ; conserver au moins environ 2 ms après le début de la salve (arrivée idéale proche de 0,875 ms). Couper la sortie avant de permuter les câbles, sans déplacer les transducteurs ni changer les réglages. Refaire le relevé dans l’autre sens.
3. Mesurer le zéro avant/après, noter température et position. Comparer à l’aveugle l’air immobile et deux flux de sens opposés, avec une référence indépendante de faible vitesse. Une simple différence brute peut inclure le biais instrumental.
4. Recommencer à flux stable, d’abord sans paroi proche puis avec une paroi parallèle à 50 mm et à 10 mm de l’axe. Si le déplacement d’une paroi produit à lui seul un courant apparent, ne pas qualifier le banc. Garder les signaux bruts, la position, les réglages et l’état du flux.

## Ce que montre la simulation

Un trajet direct + une réflexion idéale. Vitesse du son fixée à 343 m/s, flux axial uniforme, six distances (1, 2, 3, 5, 10, 20 cm), sept amplitudes d’écho par sens (0 à 45 %), trois flux (−0,10, 0, +0,10 m/s). Les amplitudes sont des hypothèses et non des probabilités. Abrégé du verdict : écart interfréquence >0,10 µs → indéterminé ; sinon le code utilise une zone morte de |retard| <0,25 µs à 40 kHz. Ces seuils illustrent le problème ; ils ne sont pas validés.

| Flux simulé | Correct | Faux positif / sens inversé | Courant manqué | Indéterminé |
|---|---:|---:|---:|---:|
| Air immobile (294) | 84 | 80 | 0 | 130 |
| Deux sens réunis (588) | 248 | 34 | 46 | 260 |

L’absence de faux courant à l’arrêt à partir de 5 cm dans ce balayage n’est pas un dégagement validé. La mesure porte sur le trajet acoustique ; elle n’identifie pas un joint, et une vitre froide peut créer de la convection.

**EN.** Use two reversible transducers 300 mm apart and capture transmit reference and receive waveform on the same oscilloscope. Reverse the connection without moving the transducers, observe zero drift, then repeat with opposite reference flows and with a parallel reflector. The model includes only one reflection; its 882 cases are synthetic, not a real-world false-positive rate.

Documentation : CC BY-SA 4.0. Schéma de principe et raccordement matériel : CERN-OHL-S-2.0.
