# Draft Airflow Frame · Cadre à courants d’air

[Lire en français](README.fr.md)

**Can an ultrasonic bench tell a real draft from an echo off the window?**

A **TRM Open Hardware Studio** project from [The Rebel Marketer](https://therebelmarketer.jlkreiss.com). We publish cases where the instrument gets it wrong so others can reproduce the test and improve the design.

![Two transducers, 30 cm apart: the direct path and a reflection off the window](bench.svg)

> **Experimental v0.1 package.** Single-axis wiring and a reproducible simulation. No physical prototype or hardware test. This is not a validated leak detector.

## The finding that changes the design

Across a 30 cm path, a flow of 10 cm/s changes the difference between ultrasound travel times in opposite directions by about **0.51 µs**. In the single-reflection model, **1 cm from a surface**, an echo can mimic that difference in still air. All three frequencies can be fooled together. The counterexample and protocol are included so it can be tested independently. The simulation neither validates the electronics nor establishes that a draft comes from a leaking seal.

| In this repository | What it is for |
|---|---|
| [Bench design and protocol](BENCH.md) | Repeat the experiment with transducers and an oscilloscope |
| [Simulation](simulate.py) and [882 results](sweep-synthetic.csv) | Check false drafts, wrong directions and indeterminate results |
| [Five software tests](test_simulate.py) | Check the reference results after each change |

Reproduce the simulation (Python 3, no external dependencies):

```sh
python3 -m unittest -v
python3 simulate.py > sweep-synthetic.csv
```

## Licences

[Bench design and schematic: CERN-OHL-S-2.0](LICENSE-CERN-OHL-S-2.0.txt) · [Documentation and synthetic data: CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt) · [Code and tests: MIT](LICENSE-MIT.txt)

Also from the Studio: [Vibration Compass](https://github.com/jlkreiss/vibration-compass) · [Sunshine Logger](https://github.com/jlkreiss/sunshine-logger). [Explore TRM](https://therebelmarketer.jlkreiss.com).
