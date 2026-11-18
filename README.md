# Reproducing data in "Microscopic Analysis and Evaluation of Thermal Elevation and Wear of Drills for Implant Site Preparation: An In Vitro Study" with a random number generator

**Summary**

- All **45 cells of Table 3**, the drilling ("usage") times of three pilot drills, are reproduced
  exactly to 2 decimals by NumPy's legacy generator with seed 42.
- The recipe is `np.random.seed(42)` followed by three `np.random.normal(mean, 0.5, 15)` calls,
  one per drill, with means 7.47, 8.12 and 7.89 s.
- The paper presents the values as stopwatch measurements by an operator, 15 per drill. It does
  not say that any values were simulated.
- The text's mean times (7.47, 7.93 and 7.754 s) are the means of the published columns. The
  conclusion that drill no. 2 was slowest rests on this table.
- Table 2 (temperatures, 1 decimal) is not reproduced by any indexed generator.

## Paper

Memè L., Bambini F., Pizzolante T., Principi M., Sampalmieri F., Mummolo S. "Microscopic
Analysis and Evaluation of Thermal Elevation and Wear of Drills for Implant Site Preparation: An
In Vitro Study." *Materials* 2024, 17(22), 5524, published 12 November 2024.
[doi:10.3390/ma17225524](https://doi.org/10.3390/ma17225524) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC11595934).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

**Table 3**, "Measurements of usage time of the cutters to drill to the desired working length
(15 mm).", has three columns ("Usage Time of Drill no. 1 in Sec", "... no. 2 ...", "... no. 3
...") of 15 values each, printed with 2 decimals. `table3_usage_time.csv` transcribes it from the
article XML; the publisher's PDF prints the same 45 values, including "7.4" and "8.3".

What the paper says about these values:

- **Methods (2.1 Study Design).** "Additionally, a second operator measured the time required
  for each drill to reach the target depth over the 15 perforations using a stopwatch".
- **Methods (2.3 Data Collection and Evaluation).** "A third operator also measured the usage time
  of these drills with a stopwatch from the start of drilling until the working length was
  reached, for a total of 15 measurements per drill."
- **Results (3).** "In addition to the temperature measurements, the time required to drill to
  the desired depth (15 mm) was recorded using a stopwatch. The values obtained from these
  measurements are shown in Table 3."
- **Statistical Analysis (4.2 Time of Use).** "In terms of usage time, pilot drill no. 2 took the
  longest time to reach the desired depth, with an average of approximately 7.93 s, compared to
  7.47 s for pilot drill no. 1 and 7.754 s for pilot drill no. 3."
- **Abstract.** "Drill no. 2 took the longest to reach the desired depth and displayed the most
  deformation."
- **Data Availability Statement.** "The original contributions presented in the study are
  included in the article, further inquiries can be directed to the corresponding author."

The words "simulation" and "simulate" occur only for the pig-rib model ("providing a realistic
simulation of clinical drilling conditions") and a schematic heat model; none refers to the
tabulated values.

## Finding

All 45 cells are reproduced, at the printed precision, by:

```python
import numpy as np
np.random.seed(42)
drill1 = np.random.normal(7.47, 0.5, 15)   # "Usage Time of Drill no. 1 in Sec"
drill2 = np.random.normal(8.12, 0.5, 15)   # "Usage Time of Drill no. 2 in Sec"
drill3 = np.random.normal(7.89, 0.5, 15)   # "Usage Time of Drill no. 3 in Sec"
# each value printed with 2 decimals
```

- **Distributions.** Each column is a normal draw with SD 0.5 s and a mean of 7.47 (drill 1),
  8.12 (drill 2) or 7.89 s (drill 3). Given the stream, the printed cells pin each mean to an
  interval about 0.002 s wide (7.4691–7.4713, 8.1195–8.1211, 7.8893–7.8908) and each SD to
  within 0.4987–0.5013; these are the only two-decimal means, and 0.5 the only one-decimal SD, inside
  those intervals (`replay.py` prints them).
- **Stream positions.** The three columns are consecutive blocks of one stream, in table
  column order: drill 1 takes draws 0–14, drill 2 draws 15–29 and drill 3 draws 30–44. Nothing
  is drawn before them.
- **No derived columns.** Table 3 has no other columns.
- **No disclosure.** The paper describes the values as stopwatch measurements and does not say
  that any were simulated.

Run `python replay.py` (NumPy only). It regenerates the table, compares every cell, writes
`compare.csv` and exits non-zero on any mismatch. Its last line is:

    45 of 45 published cells of Table 3 reproduced exactly at 2 decimals.

### Published vs generated values

Table 3 of the paper, with its column names. "Published" is the cell as printed and "generated"
is the output of the recipe above printed with 2 decimals, built from `compare.csv` (which has the
unrounded values and the differences). All 45 pairs are identical.

<table>
  <thead>
    <tr>
      <th rowspan="2">Row</th>
      <th colspan="2">Usage Time of Drill no. 1 in Sec</th>
      <th colspan="2">Usage Time of Drill no. 2 in Sec</th>
      <th colspan="2">Usage Time of Drill no. 3 in Sec</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="center">1</td><td align="right">7.72</td><td align="right">7.72</td><td align="right">7.84</td><td align="right">7.84</td><td align="right">7.59</td><td align="right">7.59</td></tr>
    <tr><td align="center">2</td><td align="right">7.4</td><td align="right">7.40</td><td align="right">7.61</td><td align="right">7.61</td><td align="right">8.82</td><td align="right">8.82</td></tr>
    <tr><td align="center">3</td><td align="right">7.79</td><td align="right">7.79</td><td align="right">8.28</td><td align="right">8.28</td><td align="right">7.88</td><td align="right">7.88</td></tr>
    <tr><td align="center">4</td><td align="right">8.23</td><td align="right">8.23</td><td align="right">7.67</td><td align="right">7.67</td><td align="right">7.36</td><td align="right">7.36</td></tr>
    <tr><td align="center">5</td><td align="right">7.35</td><td align="right">7.35</td><td align="right">7.41</td><td align="right">7.41</td><td align="right">8.3</td><td align="right">8.30</td></tr>
    <tr><td align="center">6</td><td align="right">7.35</td><td align="right">7.35</td><td align="right">8.85</td><td align="right">8.85</td><td align="right">7.28</td><td align="right">7.28</td></tr>
    <tr><td align="center">7</td><td align="right">8.26</td><td align="right">8.26</td><td align="right">8.01</td><td align="right">8.01</td><td align="right">7.99</td><td align="right">7.99</td></tr>
    <tr><td align="center">8</td><td align="right">7.85</td><td align="right">7.85</td><td align="right">8.15</td><td align="right">8.15</td><td align="right">6.91</td><td align="right">6.91</td></tr>
    <tr><td align="center">9</td><td align="right">7.24</td><td align="right">7.24</td><td align="right">7.41</td><td align="right">7.41</td><td align="right">7.23</td><td align="right">7.23</td></tr>
    <tr><td align="center">10</td><td align="right">7.74</td><td align="right">7.74</td><td align="right">7.85</td><td align="right">7.85</td><td align="right">7.99</td><td align="right">7.99</td></tr>
    <tr><td align="center">11</td><td align="right">7.24</td><td align="right">7.24</td><td align="right">8.18</td><td align="right">8.18</td><td align="right">8.26</td><td align="right">8.26</td></tr>
    <tr><td align="center">12</td><td align="right">7.24</td><td align="right">7.24</td><td align="right">7.54</td><td align="right">7.54</td><td align="right">7.98</td><td align="right">7.98</td></tr>
    <tr><td align="center">13</td><td align="right">7.59</td><td align="right">7.59</td><td align="right">8.31</td><td align="right">8.31</td><td align="right">7.83</td><td align="right">7.83</td></tr>
    <tr><td align="center">14</td><td align="right">6.51</td><td align="right">6.51</td><td align="right">7.82</td><td align="right">7.82</td><td align="right">7.74</td><td align="right">7.74</td></tr>
    <tr><td align="center">15</td><td align="right">6.61</td><td align="right">6.61</td><td align="right">7.97</td><td align="right">7.97</td><td align="right">7.15</td><td align="right">7.15</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **The text's mean times are the means of the published columns.** Drill 1: 7.4747 s (text
   7.47), drill 2: 7.9267 s (text 7.93), drill 3: 7.7540 s (text 7.754). The column SDs are
   0.4965, 0.3893 and 0.5094 s.
2. **Two cells are printed without a trailing zero:** "7.4" (row 2, drill 1) and "8.3" (row 5,
   drill 3). The generated values are 7.40087 and 8.30127, which print as 7.40 and 8.30.
3. **The text's mean temperatures are the means of the "Tip" columns of Table 2.** Drill 1:
   23.76 °C, drill 2: 23.0667, drill 3: 23.10, matching the text's 23.76, 23.07 and 23.10 °C.
   The 15 mm columns average 23.74, 23.3467 and 23.28 °C. The Methods (2.1) state "A total of thirty
   temperature measurements per drill were conducted".
4. **Drill 2 vs drill 3 temperatures.** The text reports "no statistically significant
   differences" and names no test. Welch t-tests on the published values give p = 0.807 (tip),
   0.621 (15 mm) and 0.866 (all 30), consistent with the text. Drill 1 against drills 2 and 3
   (tip) gives p = 0.0664 and 0.0705; the text describes drill 1 as heating more but reports no
   test for it.
5. **Drill 1 temperatures change level after row 6.** Rows 1–6 read 24.0–25.5 °C (15 mm) and
   24.3–25.7 °C (tip); rows 7–15 read 22.6–23.7 and 22.5–23.2 °C.

## Not explained

- **Table 2 (temperatures).** No indexed generator and seed reproduces any of its six columns,
  rows 7–15 of each column, the row-wise or column-wise sequence of the whole table, the tip
  minus 15 mm differences, or the two positions of each drill interleaved
  (`screen/table2_screen/`, an `rngdetect` deep screen of 35 sequences: 0 hits). In particular,
  no start position 0–1999 of the seed-42 stream gives any column under any affine map with 1-decimal
  rounding (`checks.py`, item 4). With one decimal and spreads of about 1 °C or less, each column
  carries much less information than Table 3, so a generator origin cannot be ruled out; it
  is simply not found.
- **Table 4 (wear distances).** It has 12 values, too few and too coarse to test.
- **The choice of means.** The means 7.47, 8.12 and 7.89 s are not explained by the paper. The
  first equals the text's reported mean for drill 1 (7.47 s); the other two differ from the
  reported means (7.93 and 7.754 s), as the drawn values average 7.9267 and 7.7540.

## Open checks

- No earlier version (thesis, preprint or conference paper) of this study was found in a web
  search. A version with the original stopwatch records, if one exists, would settle the table's
  origin.
- Ask the authors and the journal for the stopwatch records behind Table 3.

## Technical notes

- **Normal draws.** NumPy's legacy `normal(loc, scale, n)` is `loc + scale * z`, with `z` from
  the polar method, generated in pairs. Three successive calls of 15 continue one stream (the
  spare value of a pair carries over between calls), so the three columns are positions 0–14,
  15–29 and 30–44 of `RandomState(42).standard_normal(45)`; `replay.py` asserts this.
- **The screen's set-aside cell.** The screen's fit set aside row 6 of drill 2 (8.85) and claimed
  44 cells. The generated value is 8.85282, which prints as 8.85, so all 45 cells reproduce.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 3, column 'Usage Time of Drill no. 1 in Sec' | `np.random.seed(42)`, then `np.random.normal(7.47, 0.5, 15)` | — | 0–14 | 15 of 15 |
| F1B2 | Table 3, column 'Usage Time of Drill no. 3 in Sec' | `np.random.seed(42)`, then `np.random.normal(7.89, 0.5, 45)` | — | 30–44 | 15 of 15 |
| F1B3 | Table 3, column 'Usage Time of Drill no. 2 in Sec' | `np.random.seed(42)`, then `np.random.normal(8.12, 0.5, 30)` | — | 15–29 | 14 of 14 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `table3_usage_time.csv` | Table 3 (usage times, s), transcribed from the article XML |
| `table2_temperatures.csv` | Table 2 (temperatures, °C), transcribed from the article XML |
| `table4_wear.csv` | Table 4 (wear distances, mm), transcribed from the article XML |
| `replay.py` | regenerates Table 3 with NumPy and compares every cell; exits non-zero on any mismatch |
| `checks.py` | recomputed summaries and tests, and the seed-42 search for Table 2 |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published − generated), written by `replay.py` |
| `screen/` | `rngdetect` screens: Table 2 (no hits) and, as a control, Table 3 (three hits, seed 42) |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | downloaded material for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

    pip install -r requirements.txt
    python replay.py
    python checks.py
    cd rngdetect_replay_kit && python replay.py

**Funding stated** (Funding). "This research received no external funding."
