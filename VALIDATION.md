# Validation

Checks completed on December 13, 2026.

## Reproducible commands

Run from the repository root with Python 3.9+ and Node.js on PATH:

```sh
python scripts/build.py
python scripts/build.py --check --check-js
```

Both commands passed: all 36 notebook assertion statements (34 original and two certificate checks), inline JavaScript syntax, and byte-for-byte equality of index.html with a fresh notebook export. Assertions inside loops cover multiple states or presets.

## Main mathematical results

| Self-dual preset | Interval endpoints | Original LP result at μ = 0 |
| --- | --- | --- |
| Example 6.2 | 40 → 10 → 0 | Optimum 800/3 |
| Modified Example 6.2 | 40 → 100/3 → 80/3 | Infeasible |
| Conflicting bounds | 3 → 2 | Infeasible |

Verified certificates at μ = 0:

- Modified Example 6.2: x₁ + (7/3)x₂ + (2/3)x₅ + (1/3)x₆ = −80/3.
- Conflicting bounds: x₂ + x₃ = −2.
- Dual-simplex infeasible requirements: x₃ + x₄ = −2.

Each left side is a sum of nonnegative terms equalling a strictly negative RHS. The self-dual terminal endpoints remain feasible for the perturbed LPs.

Current-parameter results checked with Node and browser controls (vectors include slacks):

| Preset | μ | x(μ) | zμ |
| --- | --- | --- | --- |
| Example 6.2 | 5 | (50, 15, 0, 0, 40, 0) | 275 |
| Modified Example 6.2 | 30 | (10/3, 0, 10/3, 80, 0, 0) | 400/3 |
| Conflicting bounds | 7/3 | (2/3, 1/3, 0) | 8/9 |

## Functional checks

To reproduce the local preview:

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/#parametric-example. Completed local browser checks:

- All three self-dual presets: next/previous basis, reset, slider, and numeric/symbolic mode. Infeasible presets stop at 80/3 and 2 during normal iteration.
- Current zμ is separate from the original optimum; pivot explanations identify the interval's lower endpoint.
- Both certificate buttons show μ = 0 constraint rows and highlight the contradiction. Opening/closing preserves basis, parameter, and display mode; switching presets closes inspection.
- Dual-simplex Step 7 explains x₃ + x₄ = −2.
- Notation panels expand in all modules: bounds uses rⱼ; dual and self-dual objective coefficients use −rⱼ. Narrow-view tables scroll horizontally.
- No browser errors or warnings during the checked interactions.

The live Pages site was also checked for all three presets, slider updates, mode switching, basis navigation, and self-dual and dual certificates.

## Runtime limits

- The build uses Python's standard library and skips only the final IPython iframe-display cell. Do not use Python -O: it disables assertions.
- All seven code cells were separately executed in-process with IPython history disabled; the iframe output was captured and matched the exported HTML. Standalone Jupyter-kernel execution was not validated because Windows blocked its connection-file ACL setup (SetFileSecurity).
- These exact-arithmetic teaching solvers and checks cover the supplied presets, not general-purpose LP solving.
