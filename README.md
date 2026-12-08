<p align="center"><a href="https://harveyspecter-cmd.github.io/loti-ai-strategy-diagnostic/"><img src="assets/hero.png" alt="Partner or build? Loti AI strategy diagnostic" width="100%"></a></p>

<p align="center">
<a href="https://harveyspecter-cmd.github.io/loti-ai-strategy-diagnostic/"><b>Open the interactive research page</b></a> ·
<a href="report/Loti_AI_MSME_Strategy_Diagnostic.pdf">Report (PDF)</a> ·
<a href="report/Loti_AI_MSME_Strategy_Diagnostic.docx">Report (Word)</a> ·
<a href="data/">Data</a> ·
<a href="code/">Code</a> ·
<a href="outputs/metrics.json">metrics.json</a>
</p>

## Indian Institute of Management Ahmedabad
## Fundamental Strategic Tradeoffs and Data-Driven Decision Making, BPGP 2025-27

Individual assignment, MSME Strategy Diagnostic and Continuous Data-Driven Decision Framework.

Author is Sushant Gaurav (BPGPE202500261). Faculty is Prof. Bibek Bhattacharya. The interviewee is Hirak Chhatbar, Co-founder and CTO of Loti AI.

## The question

Loti AI protects celebrity likeness online. Its Watchtower product scans more than 100 million images and videos a day and files takedowns automatically. In 2026 it launched Interchange, a platform that licenses consented likeness to generative AI. Its critical challenge is where that licensing business should live.

| Option A, partner | Option B, build |
|---|---|
| Embed Loti as the approval layer inside GenAI platforms such as Kling and Seedance | Build Loti's own licensed GenAI ecosystem on Interchange |
| Fast reach, low build cost | Full control, sole consented source |
| Largest platforms resist an outside approver | No paid generations yet |

## The answer

Partner now and keep the own ecosystem as a gated pilot. Three independent pieces of evidence point the same way.

1. **Internal evidence.** H1 (partners lift licensing volume) is the only hypothesis that is partly supported today. Kling and Seedance began integrating after a single proof of concept.
2. **Make-or-buy logic.** The consent and rights layer is highly specific, so Loti should keep it. Generation models are a commodity, so Loti should buy them through partners.
3. **External regression on 187 peers.** Breadth pays for firms founded before 2022 (+1.45 log points of funding per extra segment, p = 0.004). Young GenAI-era firms like Loti gain no significant premium (+0.63, 95% CI −0.52 to +1.77).

<p align="center"><img src="assets/verdict.png" alt="External verdict" width="100%"></p>

## Five hypotheses

<p align="center"><img src="assets/hypotheses.png" alt="Five hypotheses" width="100%"></p>

Each hypothesis follows the course's five steps. It states that X leads to Y because Z, names its data and source, defines measures for X and Y, adds at least two controls and a moderator tested as X × M.

$$Y = \beta_0 + \beta_1 X + \beta_2 M + \beta_3 (X \times M) + \gamma \cdot \text{controls} + \varepsilon$$

| H | Claim | Verdict today |
|---|---|---|
| H1 | Integrating with a GenAI platform raises licensing volume | Partly supported |
| H2 | Celebrity tier predicts licensing opt-in | Plausible, untested |
| H3 | Time on Watchtower raises opt-in | Plausible, untested |
| H4 | Loti's own tool earns paid generations | Weak, risky |
| H5 | Parallel POCs do not reduce protection quality | Mixed |

<details>
<summary><b>Show the external regression output</b></summary>

Sample is Tracxn's synthetic media detection sector, 187 firms. X is scope, the number of business segments Tracxn tags a firm with (for example deepfake detection, face liveness, photo verification), M is founded in 2022 or later, controls are age, US and India. All OLS models use HC1 robust errors.

| Outcome | n | scope, older firms | scope, GenAI-era firms | interaction | R² |
|---|---|---|---|---|---|
| Log funding | 128 | +1.45, p = 0.004 | +0.63, CI −0.52 to +1.77 | −0.83, p = 0.28 | 0.33 |
| Log employees | 105 | +0.23, p = 0.02 | +0.22, CI 0.04 to 0.41 | −0.01, p = 0.95 | 0.49 |
| Funded, logit | 128 | +0.39, p = 0.02 | | +0.11, p = 0.70 | 0.22 |
| Survival, logit | 163 | −0.22, p = 0.12 | | | 0.05 |

Every coefficient of all eight models is in [`outputs/tables/regression_coefficients.csv`](outputs/tables/regression_coefficients.csv) and on the page.

<p align="center"><img src="outputs/figures/F01_coefficients.png" width="100%"></p>
<p align="center"><img src="outputs/figures/F03_funded_share.png" width="70%"></p>
</details>

<details>
<summary><b>Show the internal tests</b></summary>

| Test | Method | Result |
|---|---|---|
| C1 Evidence | Evidence for and against each hypothesis | Only H1 is partly supported |
| C2 Make-or-buy | Transaction cost logic | Make the rights layer, buy generation |
| C3 Breakeven | Fixed cost ÷ (price × (1 − variable share)) | 168 to 252 clients at $48K a year |
| C3 Sizing | 600M Kling videos × attach rate × fee | $0.6M to $6M at 0.1% to 1% and $1 |
| C4 Resources | Headcount series | Down 7.3% from the 2026 peak as two products launched |
| C5 Interaction | Predicted lines for H1 × approval rule | Steeper rule line favours regulated markets |
| C6 Specs | Regressions Loti can run on its own logs | Five models, unit, Y, X, M, controls |

<p align="center"><img src="outputs/figures/F04_breakeven.png" width="70%"></p>
</details>

## Repository

```
code/      01_clean_tracxn.py  02_regressions.py  03_internal_tests.py  04_figures.py  05_build_page.py
data/      raw (Tracxn peers, anonymised)  processed (samples A, B, C)  secondary (open data)  references.json
outputs/   metrics.json  tables/*.csv  figures/*.png
docs/      index.html, the GitHub Pages site
report/    submitted report, PDF and Word
```

## Reproduce

```
pip install -r requirements.txt
python code/01_clean_tracxn.py
python code/02_regressions.py
python code/03_internal_tests.py
python code/04_figures.py
python code/05_build_page.py
```

## Data notes

Peer data come from Tracxn's synthetic media detection sector, accessed through the IIM Ahmedabad subscription. Firm names are removed and only the fields used in the models are kept. Open-data series cite their sources in each CSV. Interview content appears only as a summary agreed with the interviewee, and details he asked to keep private are left out. Loti does not publish revenue, pricing or client counts, so those remain third-party estimates.

## Key references

Liedtka, J. (n.d.). *Using hypothesis-driven thinking in strategy consulting* (UV0991). Darden Business Publishing.

Rumelt, R. P. (2011). *Good strategy bad strategy, the difference and why it matters*. Crown Business.

Tracxn. (2026b). *Synthetic media detection, companies covered* [Data set]. IIM Ahmedabad subscription.

The full APA list with links is in [`data/references.json`](data/references.json), the report and the page.
