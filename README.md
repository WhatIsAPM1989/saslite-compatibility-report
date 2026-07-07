# SASLite compatibility report

Minimal, synthetic reproductions of SAS compatibility issues observed in
SASLite. No production or subject data is included.

## Confirmed on SASLite 0.4.1

`COUNT(DISTINCT ...)` with an alias returns an incorrect schema and value.

Run:

```bash
python reproduce_count_distinct.py
```

For input IDs `1, 2, 2`, SAS semantics require one output column named `cnt`
with value `2`. SASLite 0.4.1 instead produces an extra `N` column with value
`3` and the requested `cnt` column with a missing value.

Observed output:

```text
columns: ['grp', 'N', 'cnt']
rows: [{'grp': 'A', 'N': 3, 'cnt': None}]
```

Expected output:

```text
columns: ['grp', 'cnt']
rows: [{'grp': 'A', 'cnt': 2}]
```

This repository is intended as a small bug report and contribution offer. It
is not an upstream fork of SASLite.
