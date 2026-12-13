# Validation

Verified locally on December 13, 2026, after the parameter-result and certificate-view update.

## Scope and source changes

The original solver algorithms, teaching LPs, trace intervals, parameter band, and visual design were retained. The existing infeasibility proofs and endpoint logic were already correct.

Changes are in the notebook: cell 5 documents the new views; cell 6 appends exact certificate data and two assertions; cell 8 contains the current-result display, separate certificate view, endpoint labels, and collapsible notation panels. The author correction also adds the two authors to cell 0 and the page sidebar in cell 8. Other cells are unchanged from the supplied notebook. No manual HTML patch is required.

The notebook is now the updated authoritative source, not a byte-identical copy of the initial attachment. Current SHA-256: f3e27907f044c7175bc6346406c63e4c954c35eb16350396ea345bb39a1d0ad2.

## Existing checks and execution

The command **python scripts/build.py --check --check-js** passed:

- All 34 original assertion statements, plus two new certificate assertions, executed successfully. Statements inside loops run for multiple states or presets.
- Original expected endpoints remain 40 → 10 → 0; modified endpoints remain 40 → 100/3 → 80/3; conflicting-bounds endpoints remain 3 → 2.
- Both original-LP certificates have a nonzero nonnegative coefficient row and a strictly negative RHS.
- Inline JavaScript passed Node's syntax check.
- The committed index.html matched a fresh notebook export byte-for-byte.

All seven code cells were also executed in an in-process IPython shell with history disabled. The iframe HTML was captured successfully, and that export also matched index.html. A separate Jupyter-kernel launch was not repeated: the initial packaging check encountered a Windows connection-file ACL restriction (SetFileSecurity) before notebook execution.

The actual sdSolution JavaScript from the notebook was evaluated with Node against independent expected values, and the same values were verified through browser controls:

| Preset | μ | Full solution vector, including slacks | Current objective zμ |
| --- | --- | --- | --- |
| Example 6.2 | 5 | (50, 15, 0, 0, 40, 0) | 275 |
| Infeasible variant of 6.2 | 30 | (10/3, 0, 10/3, 80, 0, 0) | 400/3 |
| Conflicting bounds | 7/3 | (2/3, 1/3, 0) | 8/9 |

For Example 6.2 at μ = 5, the reference card separately reports the original μ = 0 optimum, 800/3. It does not label that value as the current objective.

## Browser verification

Tested the rebuilt HTML at http://127.0.0.1:8000/#parametric-example in the in-app browser, using actual UI controls and reloading after the final rebuild.

| Check | Observed result |
| --- | --- |
| All three presets | Correct initial states, next/previous basis transitions, and reset endpoints. |
| Parameter slider | Current solution and objective update; crossing intervals selects a covering basis. The infeasible presets clamp at 80/3 and 2 during normal iteration. |
| Endpoint explanation | At μ = 50 in the modified preset, the next pivot is explicitly described at the interval lower endpoint μ = 40. |
| Numeric / symbolic mode | Tested both modes in every preset. Numerical objective entries agree with the current result; symbolic expressions return when selected. |
| Original reference | At μ = 5 the current objective is 275, while the separately labelled original-LP reference remains 800/3. At μ = 0 the current result agrees with the original optimum. |
| Modified certificate | Opens directly from the first basis; final constraint rows are evaluated at zero. The highlighted row is x₁ + (7/3)x₂ + (2/3)x₅ + (1/3)x₆ = −80/3. |
| Conflicting-bounds certificate | Opens at nonzero μ = 7/3 without changing the current state. The highlighted row is x₂ + x₃ = −2. |
| Certificate state isolation | Opening/closing preserves the basis, parameter, and display mode. Switching the normal tableau's mode or advancing its basis leaves the certificate fixed at zero. Switching presets closes inspection; the feasible original preset has no certificate button. |
| Notation panels | Expanded in all three modules. Bounds identifies its πⱼ row as rⱼ; dual and self-dual explain −rⱼ objective coefficients. Dual notes distinguish y = −π in the theory model from y = π in the walkthrough/geometry. |
| Rendering | Current/reference cards and highlighted certificate rows visually inspected in the narrow viewport. Tables retain horizontal scrolling. |
| Browser logs | No errors or warnings during the checked interactions. |

Certificate inspection is explicitly labelled as a proof view, not a feasible solution or an iteration step. The displayed final-basis constraint rows omit the objective row, so no extrapolated objective is presented as an optimum of the infeasible original LP.

## Retained infeasibility demonstrations

The original dual-simplex infeasible-requirements preset is unchanged. Its final row has coefficients [0, 0, 1, 1] and RHS −2. Steps 4 and 7 explain why x₃ + x₄ = −2 contradicts nonnegative slacks; Step 4 also explains why no entering variable exists. The exact-arithmetic assertions still pass.

The self-dual terminal endpoint is feasible for the perturbed problem. Its certificate excludes smaller parameters, including μ = 0. Inspection evaluates the same final equations directly at zero.

## Release scope

README and the submission ZIP were updated. GitHub Pages configuration is unchanged: checks run on pushes and pull requests, and deployment is restricted to main, publishing only index.html and .nojekyll.

The ZIP was checked for integrity and inclusion of all ten project files, including hidden configuration; its contents match the project files. The public repository is https://github.com/YihuayangZ/simplex-methods. GitHub Pages uses the GitHub Actions source. Deployment and live verification succeeded; no email was sent.

## Author correction and publication preparation

The author line is XINZHU LENG and YIHUAYANG ZHAO, preserving the original name order. Only the author-specific LEN spelling was corrected; no global code replacement was used. README, the notebook introduction, and the generated page now credit both authors. XINZHU LENG links to https://github.com/lengxinzhu317.

After the attribution update, all 36 notebook assertions, JavaScript syntax, and fresh-export equality passed. The ten-file upload allowlist is: .gitattributes, .gitignore, .nojekyll, .github/workflows/pages.yml, README.md, VALIDATION.md, requirements.txt, scripts/build.py, simplex_bounds.ipynb, and index.html. It excludes the professor’s email screenshot and unrelated personal/course files.

GitHub account confirmed: YihuayangZ. After checking that no same-name project existed, the public simplex-methods repository was created. The collaborator invitation for lengxinzhu317 was sent successfully; GitHub reports Pending Invite, awaiting her response. README links to the published demo.

## Live publication verification

Verified on December 13, 2026 at https://yihuayangz.github.io/simplex-methods/ in the in-app browser. The first [Pages workflow run](https://github.com/YihuayangZ/simplex-methods/actions/runs/49173357257) completed successfully, including build checks and deployment.

- The live page loaded the presentation and both corrected author names; XINZHU LENG links to the requested GitHub profile.
- All three self-dual presets loaded. The slider at μ = 5 showed x(5) = (50, 15, 0, 0, 40, 0); numeric mode showed 275 and symbolic mode restored μ expressions.
- Both original-LP certificate buttons displayed their expected contradictory equations. Closing inspection and returning to the previous basis restored the normal walkthrough.
- The deployed dual-simplex infeasible preset reached Step 7 and displayed the contradiction x₃ + x₄ = −2 with nonnegative slacks.
- No browser errors or warnings were reported during the checked interactions. The fuller local interaction matrix above was verified before publication; the published notebook and HTML match those checked files.
