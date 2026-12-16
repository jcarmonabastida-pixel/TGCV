# Statistical power and experimental design calibration

Documentary candidate v0.2 — based on the evidence matrix; unpublished.

## Question

How does the statistical test behave under no effect and under simulated effects of different sizes?

## Context

Power is the frequency with which a procedure detects an effect under specified conditions. Null calibration examines false-positive frequency.

## Main finding

The design is characterised under the frozen simulation model; existence of the phenomenon in real systems is not demonstrated.

## Design

Monte Carlo simulation of five sample sizes (1728, 2304, 3456, 5184, 6912) and eight effects (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.75, 1), with 1000 planned replicates per cell.

![Monte Carlo design with five sizes and eight effects.](figures/next4-design.en.light.svg)

*Monte Carlo design with five sizes and eight effects.* ([Dark theme](figures/next4-design.en.dark.svg))

![Grid of 40 design combinations; does not depict power rates.](figures/next4-grid.en.light.svg)

*Grid of 40 design combinations; does not depict power rates.* ([Dark theme](figures/next4-grid.en.dark.svg))

## Results

Null rejection rates: 4.2%, 4.7%, 5.2%, 5.8% and 5.105%. Mean close to 5%. Rejection rates are nondecreasing with sample size or positive effect across the registered grid.

![Documented null rejection rates against the nominal 5% level.](figures/next4-null.en.light.svg)

*Documented null rejection rates against the nominal 5% level.* ([Dark theme](figures/next4-null.en.dark.svg))

## Checks

40/40 cells covered. One invalid replicate in the last null cell: 51/999 rejections. Aggregation integrity passed according to the matrix.

## Limits and open questions

Power depends on the frozen generating model and procedure. No extrapolation to real data or invented unrecovered power rates.

## Relationship with TGCV

Provides a methodological reference for interpreting future contrasts, without upgrading construct evidence.

## Scientific references

TGCV — Monte Carlo simulation of experimental design power and calibration.
