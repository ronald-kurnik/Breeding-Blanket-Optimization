# Breeding-Blanket Optimization under Neutron and Thermal Constraints

Constrained multi-physics optimization of a fusion breeding blanket. The objective is to maximize the tritium breeding ratio (TBR) while respecting structural temperature limits and magnet nuclear-heating limits.

## Goal
- Achieve TBR ≳ 1.05–1.15 so the plant breeds more tritium than it consumes.
- Keep peak structural temperature below material allowables (example limit 550 °C).
- Keep residual nuclear heating in the superconducting magnets below a few kW/m³.

## Tritium Production and Harvesting
Neutrons from the D-T reaction breed tritium in lithium-bearing material:
- 6Li + n → 4He + T + 4.8 MeV
- 7Li + n → 4He + T + n – 2.5 MeV

The bred tritium is extracted by a purge gas or by circulating liquid metal, then purified and returned as fuel. Permeation into structures or coolant constitutes a loss term that must still be recovered.

## Design Variables (example)
- Breeding-zone thickness
- Shield thickness
- Lithium-6 enrichment
- Coolant-channel spacing

## Surrogate Models Used in the Demo
Fast analytic stand-ins (replaceable by real neutronics + thermal results):
- TBR increases with thickness and enrichment, then saturates.
- Peak structural temperature rises with blanket thickness and channel spacing.
- Magnet heating falls exponentially with total blanket + shield thickness.

## Optimization Result
A constrained optimizer (differential evolution) locates the highest TBR that satisfies both the temperature and magnet-heating inequalities.

![TBR trade-off surface with optimum](Breeding_Blanket_Optimization.png)

*Placeholder: contour plot of TBR versus blanket thickness and Li-6 enrichment, feasibility boundary, and optimal point marked.*

## Discussion
Breeding-blanket design is a constrained optimization problem spanning neutronics, thermal-hydraulics, and materials limits. A surrogate-based scan quickly reveals the trade-offs and the location of the feasible optimum; the same workflow accepts high-fidelity analyses when they are available.

## Code
Self-contained Python script using NumPy, SciPy, and Matplotlib. No external neutronics package required for the demonstration.
