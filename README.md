# Simplex Methods

Interactive illustrations of simplex with variable bounds, dual simplex, and self-dual parametric simplex.

**Authors:** [XINZHU LENG](https://github.com/lengxinzhu317) and YIHUAYANG ZHAO  
**Course:** ISyE 6661 — Linear Optimization, Georgia Institute of Technology  
**Instructor:** Craig A. Tovey

**Live demo (publication pending):** [GitHub Pages](https://yihuayangz.github.io/simplex-methods/)

## Run

Open [index.html](index.html) in a modern browser. It contains the presentation, trace data, and math font; no server or internet connection is required. For a local web preview:

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Visit http://127.0.0.1:8000. Use the sidebar to select a lesson and the walkthrough controls to advance, reset, switch examples, or adjust the plots and parameter.

## Source and checks

[simplex_bounds.ipynb](simplex_bounds.ipynb) is the authoritative source for the solvers and presentation. The original teaching examples and solver algorithms are retained. Python 3.9 or later can rebuild the site using only the standard library:

```sh
python scripts/build.py
python scripts/build.py --check --check-js
```

The second command also requires Node.js. It executes all 36 notebook assertions (34 original and two certificate checks), checks JavaScript syntax, and verifies that `index.html` matches a fresh export. The build skips only the final IPython iframe display cell. To run all cells interactively:

```sh
python -m pip install -r requirements.txt
jupyter lab simplex_bounds.ipynb
```

Run all cells to generate `simplex_bounds.html` and display the presentation inline. The teaching solvers use exact rational arithmetic for the supplied presets; they are not general-purpose LP solvers.

## Infeasibility demonstrations

- **Self-dual parametric simplex → Tableau walkthrough:** both infeasible presets have an **Inspect the original LP at μ = 0** button. It opens a separate certificate view with the final constraint rows evaluated at zero and the contradictory row highlighted. Opening or closing it preserves the normal basis, slider, and display mode. The conflicting-bounds certificate is `x₂ + x₃ = −2`; the modified Example 6.2 certificate is `x₁ + (7/3)x₂ + (2/3)x₅ + (1/3)x₆ = −80/3`.
- **Dual simplex → Tableau walkthrough:** select **Infeasible requirements** and advance to the certificate. The row `x₃ + x₄ = −2`, with both slack variables nonnegative, explains the contradiction as well as the absence of an entering variable.

The self-dual slider follows feasible perturbed problems and stops at μ = 2 or 80/3 for the infeasible presets. The current result shows `x(μ)` and `zμ = cμᵀx(μ)`. The original Example 6.2 optimum at μ = 0 is labelled separately; pivot explanations refer to the current interval's lower endpoint. **Notation / Sign convention** in each module explains the reduced costs, dual prices, and objective-row signs.

See [VALIDATION.md](VALIDATION.md) for verification results.

## GitHub Pages

Upload this folder's contents to the root of a GitHub repository with a `main` branch. In **Settings → Pages → Build and deployment**, select **GitHub Actions**. Push to `main` or run the **Pages** workflow manually. Pull requests run checks without deploying.

The workflow checks the notebook export and publishes only `index.html` and `.nojekyll`. GitHub provides the live URL in the deployment summary. No repository-specific URL or credentials are embedded in the project.

## Reference

Craig A. Tovey. *Linear Optimization and Duality: A Modern Exposition*. CRC Press, 2021. ISBN 978-1-4398-8746-2. See §6.1 (pp. 175–180), §6.2 (including §6.2.1), and §6.4 (Example 6.2). [Publisher](https://www.routledge.com/9781439887462).

The presentation identifies the textbook example and its modified variant; the other models are teaching examples. The embedded STIX Two Math font is distributed under the SIL Open Font License 1.1; its copyright and full license are retained in the notebook and HTML.
