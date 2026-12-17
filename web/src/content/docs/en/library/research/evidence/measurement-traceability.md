---
title: "Measurement and traceability: from questionnaire to indicator"
pagefind: false
---


## Scientific question
How can we verify what an indicator measures before using it to study outcomes or value? Traceability connects meaning, physical variables, coding, construction rules and independent reproduction. Reproducing a measure does not establish causal or normative validity.

## Morocco case
The microcredit and women's autonomy study uses an endline survey of 5551 records. Independent reconstruction in Python 3.14 and pandas follows the historical Stata outcome-construction program, lines 1547–1577, without executing Stata. The first nine indicators represent independent activity and autonomy over materials, inputs, production and trade. The additional question J9b remains separate.

## From responses to indicators
For each of the first ten dimensions, a household receives one if at least one of eleven slots contains an affirmative response (code 1), otherwise zero, under the historical rule. The remaining four dimensions receive one for responses 3 or 4. The audit of the first nine questions found no observed codes outside 1, 2 and −99. Code −99 means do not know/no response; it should not be interpreted semantically as a negative response even though the historical rule does not count it as affirmative.

| Dimension | Records with indicator equal to one |
|---|---:|
| Independent activity | 510 |
| Decision on materials | 383 |
| Autonomous purchase of materials | 125 |
| Decision on inputs | 373 |
| Autonomous purchase of inputs | 121 |
| Production decision | 353 |
| Potentially tradable production | 240 |
| Decision to trade | 121 |
| Autonomous trade | 73 |
| Additional question J9b | 326 |
| J10 | 1680 |
| J11 | 1847 |
| J12 | 3141 |
| J13 | 3256 |

The final five labels remain questionnaire references until their specific semantics are verified; names are not invented. Counts refer to household indicators, not individual women.

![Traceability from question to reconstructed measure.](/images/research/editorial/S05/measurement-trace.en.light.svg)

*Traceability from question to reconstructed measure.*

![Affirmative counts by indicator in 5,551 households.](/images/research/editorial/S05/indicator-counts.en.light.svg)

*Affirmative counts by indicator in 5,551 households.*

## Standardization and aggregation
Each indicator <math><msub><mi>x</mi><mi>i</mi></msub></math> is standardized using its mean and sample standard deviation <math><msub><mi>s</mi><mi>i</mi></msub></math>.

<div class="editorial-equation"><math display="block"><mrow><msub><mi>z</mi><mi>i</mi></msub><mo>=</mo><mfrac><mrow><msub><mi>x</mi><mi>i</mi></msub><mo>−</mo><mover><msub><mi>x</mi><mi>i</mi></msub><mo>¯</mo></mover></mrow><msub><mi>s</mi><mi>i</mi></msub></mfrac></mrow></math></div>

The historical expression is:

<div class="editorial-equation"><math display="block"><mrow><mi>I</mi><mo>=</mo><msub><mi>z</mi><mn>1</mn></msub><mo>+</mo><mn>2</mn><msub><mi>z</mi><mn>2</mn></msub><mo>+</mo><msub><mi>z</mi><mn>4</mn></msub><mo>+</mo><mo>⋯</mo><mo>+</mo><msub><mi>z</mi><mn>14</mn></msub></mrow></math></div>

This rule duplicates the second dimension and omits the third. Reconstruction explicitly preserves this anomaly; correcting it would be a different specification, not faithful reproduction.

![Historical rule weights, including duplication and omission.](/images/research/editorial/S05/historical-weights.en.light.svg)

*Historical rule weights, including duplication and omission.*

## Reconstruction result
N = 5551; mean approximately zero; sample standard deviation 8.218129454; minimum −5.965017097; maximum 53.466739700; zero missing values in the constructed index. The record verifies the complete operational chain within the defined scope. The data did not contain precomputed index or indicator variables. Zero mean follows from standardization, not absence of autonomy; the aggregate index is not standardized to unit variance. Zero missing index values do not imply absence of questionnaire nonresponse.

## Contribution and limitations
Reconstruction verifies fidelity to the historical specification, not that the anomaly is desirable, that the measure exhaustively represents autonomy, or that microcredit causes changes in it. Nor does it identify accessibility, trajectories or TGCV value. Independent valuation requires justification of objective, direction, aggregation and reference before testing. Correcting the index would require a separate authorized analysis.

## Continue investigating
See possibilities and value construction and empirical identification. Study reference: DOI 10.1257/app.20130535; registered replication package DOI 10.3886/E116333V1. Traceability in the editorial dossier.

## Related reading

- [Access to financial services](/en/library/research/evidence/kgfs/)
- [Empirical identification](/en/library/research/evidence/empirical-identification/)
- [Possibilities and value](/en/library/research/evidence/possibilities-value/)

[Return to evidence index](/en/library/research/evidence/)
