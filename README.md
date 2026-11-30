# Four inputs for a regression suite

A reproducible COMP 3520 experiment comparing one Codex-selected suite with exact random baselines for eight Python statistics functions.

## Reproduce

Run from this directory with Python 3.10 or later. The recorded run used CPython 3.14.6 on macOS arm64. The experiment needs only the standard library, with no installation, network, API key or model calls.

    python3 -B -m unittest -v
    python3 -B study.py > results/summary.txt
    python3 -B sensitivity.py

In a Git checkout, use `git diff --exit-code -- results` to compare your regenerated results with the archived run. Expected totals are 59 distinguishable variants out of 72, 57 kills by the fixed suite, 44.9888 expected uniform kills, and 48.5722 expected length-matched kills. Of 9,720 matched suites, 42 kill 57 and none kill more.

## Data and analysis

- design.json contains the complete AI output used as data, its selection context, target APIs, alphabet, and length cap. The replay uses this exact output. A fresh model run was not part of the study.
- study.py generates the Cartesian product of the alphabet for each allowed length, evaluates all nine preprocessing variants per function, writes raw results and calculates both expectations. The unmodified Python statistics function supplies the oracle. Input lists, transforms and runner were created for this study. No third-party source code or datasets are redistributed.
- results/observations.csv has one row per function, transform and input. Oracle and observed outcomes are JSON pairs containing a value or exception class. differs marks an observable change. ai_input records membership in the fixed suite.
- results/faults.csv retains every variant, including those with zero witnesses, with its first distinguishing input (blank if none), AI kill indicator and both random probabilities.
- results/summary.txt groups counts by target. sensitivity.py independently enumerates the exact distribution of scores for suites with one empty, one singleton and two distinct length-four lists. results/length_matched_distribution.csv gives multiplicities.
- test_study.py checks probability arithmetic, exception handling, order-sensitive ties and duplicate handling. To inspect a miss, compare median_high([-1,-1,0]) with median_high([-1,0]).
- API source and semantics: https://docs.python.org/3/library/statistics.html. Interpret order and exception class as specified in the paper. Equivalence refers only to the declared finite domain.

## Provenance and limitations

Codex designed the experiment, selected the inputs, implemented the runner and analysis, executed the experiment and drafted the paper. Input selection and fault design shared a context; no blind or independent model generations are claimed. The length-matched analysis was added after observing the primary comparison. Both original misses remain in all results. There were no post-run edits to the AI suite or the fault definitions.

## Package a specific revision

Use `git rev-parse HEAD` for the paper's implementation commit. From a checkout, run `git archive --format=zip --prefix=implementation/ -o ../COMP3520_Implementation.zip HEAD` to reproduce the source snapshot. The paper is distributed separately so it can cite the exact archived commit.
