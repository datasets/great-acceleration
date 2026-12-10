Twenty-four indicators from the **October 2014 Great Acceleration compilation** by the International Geosphere-Biosphere Programme and Stockholm Resilience Centre, associated with Steffen and colleagues' 2015 paper. This is a historical edition, not current environmental monitoring.

## What stands out

World population in the compilation rises from about **740 million in 1750 to 6.9 billion in 2010** — more than nine times as many people. The population series uses modeled historical estimates, with decadal points.

## Using the data

`observations.csv` contains 5,493 numeric values across 24 indicators and 54 indicator-region series. Its key is `indicator_id, region, year`. `indicators.csv` supplies the original captions, source references and definitions; `coverage.csv` gives each series' actual first year, last year and count. Missing source cells and Excel `#N/A` are omitted, so absent observations are not zeros. Original zero values are retained. The parser adds no interpolation, although several author series are themselves smoothed, reconstructed or modeled.

Coverage is uneven: most series end around 2010, atmospheric gases include 2013.5, and two source model points extend to 2035 and 2050. These two points are marked as projections beyond the compilation year. A numeric year preserves the original fractional year rather than truncating it. Tourism's `2010*` becomes year 2010 with its asterisk recorded in `note`; the workbook does not explain that asterisk. The final three nitrous-oxide values are marked preliminary, as in the source.

OECD membership is fixed at 2010 throughout history. BRICS means Brazil, Russia, India, China and South Africa as defined by the authors; `rest` is the remaining countries. Regional splits are available for ten socioeconomic indicators, with coverage varying by region and indicator.

Units vary by indicator: never sum the `value` column across indicators. The domesticated-land worksheet labels its unit “Percentage” but stores values around 0.08–0.38, consistent with fractions of land area. We retain those numeric cells and explicitly label the unit as a source numeric fraction, with the original caption alongside it. No percentage conversion is applied. The transportation caption says annual new vehicles, while the column is labeled million vehicles and its large totals suggest a different interpretation; we preserve its values and flag this unresolved definition ambiguity. Ozone measures October decline over Halley, Antarctica, rather than global ozone loss. Temperature is the source's 20-year Gaussian-smoothed HadCRUT4 anomaly relative to 1961–1990. Ocean acidity is modeled hydrogen-ion concentration, including RCP8.5 after 2005; terrestrial biosphere degradation is a modeled mean-species-abundance decline. These are distinct measures, not a single causal test.

## Source and licence

Authors: Will Steffen, Wendy Broadgate, Lisa Deutsch, Owen Gaffney and Cornelia Ludwig. [Study, The Anthropocene Review (2015)](https://doi.org/10.1177/2053019614564785). The workbook identifies itself as “The Great Acceleration data (October 2014)” and names IGBP and Stockholm Resilience Centre as compilers.

igbp.net has lapsed. The workbook is byte-identical (same SHA-256) to IGBP's original download as archived by the Wayback Machine on 5 Oct 2025: http://web.archive.org/web/20251005191320/http://www.igbp.net/download/18.950c2fa1495db7081ebc7/1421334707878/IGBPGreatAccelerationdatacollection.xlsx

**No licence is stated in the workbook.** IGBP's website terms (archived: http://web.archive.org/web/2020/http://www.igbp.net/news/news/news/useofandaccesstocontentonthiswebsite.5.950c2fa1495db7081e1b53b.html) allow use of material it produced in-house with credit; the workbook compiles third-party series (HYDE, CSIRO and others), whose own terms apply. The earlier DataHub package displays CC BY 4.0, but that grant is not stated in the archived workbook and has not been independently verified here. The archive provenance records this limit, the actual retrieval URL and SHA-256. Reusers should assess applicable rights and cite the compilers and paper. This package records source terms rather than claiming an open licence.

## Reproduce and upkeep

This is a **frozen snapshot**, retrieved 10 December 2026 from the October 2014 compilation. No scheduled refresh runs. Install `python3 -m pip install -r requirements.txt`, then run `node scripts/build.mjs` offline. The build verifies the archived workbook hash, all 24 sheets, typed cells, unique keys, fixed per-series coverage and sentinel values, including retained zeros and fractional years.

Run `node scripts/validate-datapackage.mjs .` and `node scripts/check.mjs scripts/dataset-check.mjs --name great-acceleration`. Any future edition needs a new source and terms review, independent fact check and a data gate before publication; do not silently backfill modern values into this edition.
