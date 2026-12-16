# PC-3458 · Recovering vacuum near-horizon data from the metric

**Claim: partial result** for *Classification of higher-dimensional asymptotically flat stationary vacuum black holes*.

Fix a smooth connected closed horizon section of dimension $n=D-2\ge3$.
How many vacuum pairs $(h,F)$ can its metric support before quotienting by
isometries? The answer requires no rotational symmetry assumption.

| Pairs | Criterion | Example |
| --- | --- | --- |
| 0 | Non-Ricci-flat and either reconstruction test fails | Round unit three-sphere |
| 1 | Ricci-flat | Flat torus |
| 2 | Positive first eigenvalue and a nonzero central Killing square root after the scalar solve | Extremal two-spin Myers–Perry; Kerr times a flat torus |

[Proof and references](PROOF.md) gives the metric-only equation, the global
sign argument and the finite-dimensional test. The result concerns intrinsic
data on a degenerate section, not existence or classification of exteriors.
See also the [development timeline](AI_TRAJECTORY.md) and [issue text](ISSUE_BODY.md).

## Reproduce

From the repository root, using Python 3.13 and a POSIX shell:

```sh
set -eu
python3 -m venv venv
venv/bin/python -m pip install -r requirements.txt
for name in certify_bh5d verify_nhg_families; do
    venv/bin/python "scripts/$name.py" > "venv/$name.txt"
    cmp "outputs/$name.txt" "venv/$name.txt"
    cat "venv/$name.txt"
done
shasum -a 256 -c SHA256SUMS
```

The first script checks the exponent, square identity and Kerr product in
coordinates. The second uses orbit geometry for the two-spin family and Kerr
product, and computes the round sphere obstruction. Both use exact SymPy
algebra and read no external data. The analytic proof is in `PROOF.md`.
The manifest covers the distributed files except itself and `ISSUE_BODY.md`,
whose two link placeholders are replaced when submitting.
