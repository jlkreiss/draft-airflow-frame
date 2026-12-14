# Cadre à courants d’air · Draft Airflow Frame

**L’air passe-t-il vraiment par cette fenêtre, ou est-ce la vitre qui trompe le capteur ?**  
*Can a small ultrasonic bench tell a real draft from an echo?*

Un projet du **TRM Open Hardware Studio**, par [The Rebel Marketer](https://therebelmarketer00.wixsite.com/the-rebel-marketer). Nous publions aussi les cas où nos instruments se trompent, pour que d’autres puissent refaire l’essai et améliorer le montage.

![Schéma de principe : deux transducteurs à 30 cm, trajet direct et réflexion sur la vitre](bench.svg)

> **Dossier expérimental v0.1.** Schéma de raccordement et simulation reproductible. Aucun prototype ni essai sur matériel. Ce n’est pas un détecteur de fuite validé.

## Le résultat qui change la conception

Sur un trajet de 30 cm, un courant de 10 cm/s produit environ **0,51 µs** d’écart entre les deux sens. Dans le modèle, à **1 cm d’une paroi**, un écho peut imiter cet écart alors que l’air est immobile. Trois fréquences peuvent se tromper ensemble. Nous publions le contre-exemple et un protocole pour le mettre à l’épreuve.

| Dans le dépôt | À quoi ça sert |
|---|---|
| [Plan de banc et protocole](BENCH.md) | Refaire l’essai avec des transducteurs et un oscilloscope |
| [Simulation](simulate.py) et [882 résultats](sweep-synthetic.csv) | Vérifier les faux courants, les erreurs de sens et les cas indéterminés |
| [Cinq tests logiciels](test_simulate.py) | Retrouver les résultats de référence à chaque modification |

Reproduire la simulation (Python 3, aucune dépendance externe) :

```sh
python3 -m unittest -v
python3 simulate.py > sweep-synthetic.csv
```

**EN.** An open, single-axis research bench to investigate weak indoor drafts. It compares ultrasound travelling both ways between two transducers. The reproducible single-reflection model exposes false positives near a surface; it neither validates the electronics nor establishes that a draft comes from a leaking seal. An independent bench measurement is the next step.

## Licences

[Plans et schéma du banc : CERN-OHL-S-2.0](LICENSE-CERN-OHL-S-2.0.txt) · [Documentation et données synthétiques : CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt) · [Code et tests : MIT](LICENSE-MIT.txt)

Du même studio : [Boussole à vibrations](https://github.com/jlkreiss/vibration-compass) · [Compteur de soleil](https://github.com/jlkreiss/sunshine-logger). [Découvrir TRM](https://therebelmarketer00.wixsite.com/the-rebel-marketer).
