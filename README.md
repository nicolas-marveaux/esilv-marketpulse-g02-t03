# ESILV MarketPulse


## Livraison équipe G02-T03

### Résultat

MarketPulse compare **AAPL (Apple Inc.)** à son benchmark, le **S&P 500**, sur la même période et aux mêmes dates :

- rendement simple de l'instrument et du benchmark sur la période (en %) ;
- performance relative = rendement instrument − rendement benchmark (en points de pourcentage) ;
- séries en base 100 (premier point commun = 100).

Exécution de référence (mode `APPROVED_SAMPLE`, 1 mois, quotidien, 21 dates communes) :

| Indicateur | Valeur |
|---|---|
| Rendement AAPL | +6.48 % |
| Rendement S&P 500 | +2.15 % |
| Performance relative | +4.33 pts |

Le CLI et le dashboard Dash affichent le même dictionnaire produit par `build_market_snapshot()` : aucune nouvelle acquisition ni aucun recalcul financier dans Dash.

### Installation

Version testée : Python 3.14.2.

```bash
git clone https://github.com/nicolas-marveaux/esilv-marketpulse-g02-t03.git
cd esilv-marketpulse-g02-t03
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Dépendances directes (`requirements.txt`) : `dash`, `plotly`, `yfinance`.

### Commandes

```bash
python src/main.py
python src/dashboard.py
```

Dashboard : http://127.0.0.1:8050 en local, ou port 8050 transféré dans Codespaces. Arrêt du serveur : `Ctrl+C`.

### Modes Bloomberg

- **APPROVED_SAMPLE** : mode utilisé par l'application, à partir des données d'échantillon autorisées de `data/sample/`. C'est le chemin reproductible du projet.
- **LIVE** : non implémenté. `fetch_bloomberg_prices(..., mode="LIVE")` lève `NotImplementedError`. Aucune connexion LIVE n'est simulée.
- Accès au Terminal testé par Kelyan Louvet via Splashtop (instruments `AAPL US Equity` et `SPX Index`). [À compléter avec Kelyan : accès obtenu ou non, données consultées.] Une session Terminal ouverte sur un poste distant ne rend pas l'API Python `blpapi` accessible depuis Codespaces.

### Validations

```bash
python tests/test_snapshot.py
python tests/test_consistency.py
```

- `test_snapshot.py` : refuse une comparaison avec 0 ou 1 date commune (`ValueError`) et accepte 2 dates communes.
- `test_consistency.py` : vérifie sur un seul snapshot que les deux séries ont les mêmes dates, que chaque série base 100 commence à 100, que la performance relative égale la différence des rendements (avec tolérance) et que la figure Plotly reprend exactement les valeurs du snapshot.

### Contributions

| PR | Contenu | Auteur |
|---|---|---|
| #5 | Provider Yahoo Finance | Nicolas Marveaux |
| #6 | Module analytics | Baptiste Palasi |
| #9 | Provider Bloomberg (APPROVED_SAMPLE) | Kelyan Louvet |
| #10 | Mapping des champs Bloomberg | Nicolas Marveaux |
| #11 | Snapshot et CLI | Kelyan Louvet |
| #12 | Dashboard Dash | Nicolas Marveaux |
| #13 | Release : dépendances, test de cohérence, README | Baptiste Palasi |

### Limites

- Pas de connexion Bloomberg LIVE.
- Bonus Plotly/Dash du TD11 (infobulles, sélecteur de dates, tableau, export CSV) non réalisés.

<p align="center">
  <img
    src="https://www.itii-pdl.com/wp-content/uploads/2024/11/logo_esilv_couleur.jpg?ver=1733410620"
    alt="ESILV - De Vinci Higher Education"
    width="100"
  />
</p>

[![Course: MESIFI472326](https://img.shields.io/badge/course-MESIFI472326-1f6feb.svg)](docs/06_TD_SEQUENCE_AND_LEARNING_PATH.md)
[![ESILV A4](https://img.shields.io/badge/ESILV-A4-111827.svg)](docs/00_MARKETPULSE_FUNCTIONAL_CONTRACT.md)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB.svg)](https://www.python.org/)
[![Labs](https://img.shields.io/badge/labs-12-2ea44f.svg)](docs/labs/README.md)
[![TD](https://img.shields.io/badge/TD-18h-orange.svg)](docs/06_TD_SEQUENCE_AND_LEARNING_PATH.md)
[![Status](https://img.shields.io/badge/status-baseline%20ready-success.svg)](docs/16_TEACHING_BASELINE_RELEASE.md)

**MarketPulse** is the progressive teaching project for the **ESILV A4 - Python, Git, Linux** module.

> Acquire market data from several provider stages, normalize it to one canonical contract, compare one instrument with its benchmark, then expose the same application result through the terminal and a Dash dashboard.

### ⚡ Languages and Tools

<p align="center">
  <a href="https://www.python.org/" target="_blank" rel="noreferrer" title="Python">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" alt="python" width="40" height="40"/>
  </a>
  <a href="https://git-scm.com/" target="_blank" rel="noreferrer" title="Git">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/git/git-original.svg" alt="git" width="40" height="40"/>
  </a>
  <a href="https://github.com/" target="_blank" rel="noreferrer" title="GitHub">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/github/github-original.svg" alt="github" width="40" height="40"/>
  </a>
  <a href="https://www.kernel.org/" target="_blank" rel="noreferrer" title="Linux">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/linux/linux-original.svg" alt="linux" width="40" height="40"/>
  </a>
  <a href="https://www.gnu.org/software/bash/" target="_blank" rel="noreferrer" title="Bash">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/bash/bash-original.svg" alt="bash" width="40" height="40"/>
  </a>
  <a href="https://finance.yahoo.com/" target="_blank" rel="noreferrer" title="Yahoo Finance / yfinance">
    <img src="https://logos-world.net/wp-content/uploads/2020/10/Yahoo-Emblem.png" alt="yahoo" width="40" height="40"/>
  </a>
  <a href="https://dash.plotly.com/" target="_blank" rel="noreferrer" title="Dash">
    <img src="https://img.shields.io/badge/Dash-008DE5?logo=plotly&amp;logoColor=white" alt="dash" height="40"/>
  </a>
  <a href="https://plotly.com/python/" target="_blank" rel="noreferrer" title="Plotly">
    <img src="https://cdn.simpleicons.org/plotly/3F4F75" alt="plotly" width="40" height="40"/>
  </a>
  <a href="https://www.bloomberg.com/professional/" target="_blank" rel="noreferrer" title="Bloomberg">
    <img src="https://img.shields.io/badge/Bloomberg-000000?logo=bloomberg&amp;logoColor=white" alt="bloomberg" height="40"/>
  </a>
</p>

## What students build

MarketPulse starts deliberately small and evolves across 12 practical labs.

The common business model is:

```text
1 Instrument
+
1 Benchmark
+
1 Provider
+
1 Historical Window
+
1 Interval
+
Performance Comparison
```

CORE defaults:

```text
Instrument : AAPL - Apple Inc.
Benchmark  : S&P 500
Lookback   : 1 month
Interval   : Daily
```

The provider progression is:

```text
CSV / JSON
    |
    v
Yahoo Finance
    |
    v
Bloomberg stage
    |
    v
Canonical Market Data
    |
    v
Shared Analytics
    |
    v
Application Snapshot
    |
    +----------------+
    |                |
    v                v
Terminal            Dash
```

## Core analytical contract

The required financial concepts stay intentionally small:

```text
period return
+
base-100 normalization
+
relative performance
```

Daily returns, volume analysis and richer quantitative indicators are optional extensions.

The central business question is:

> Is the selected instrument outperforming or underperforming its benchmark over the same period and frequency?

See [the functional contract](docs/00_MARKETPULSE_FUNCTIONAL_CONTRACT.md).

## Application architecture

The frozen 18-hour CORE Python structure is:

```text
src/
├── main.py
├── analytics.py
├── dashboard.py
└── providers/
    ├── __init__.py
    ├── yahoo_provider.py
    └── bloomberg_provider.py
```

Responsibilities:

```text
providers/
=
provider-specific acquisition
+
normalization to canonical rows

analytics.py
=
alignment
+
period return
+
base 100
+
relative performance

main.py
=
application orchestration
+
build_market_snapshot(...)
+
terminal presentation

dashboard.py
=
Dash presentation
+
snapshot consumption
```

The application result shared by terminal and Dash is defined in [the snapshot contract](docs/12_MARKETPULSE_APPLICATION_SNAPSHOT_CONTRACT.md).

The design principle is:

```text
Acquire once
normalize once
calculate once
present many times
```

## How to run the project

### Prerequisites

- Python 3 installed (check with `python --version` or `python3 --version`)
- Git installed

### 1. Clone the repository and switch to this branch

```bash
git clone https://github.com/nicolas-marveaux/esilv-marketpulse-g02-t03.git
cd esilv-marketpulse-g02-t03
git switch Branche-Baptiste
```

### 2. Install dependencies

At this stage, MarketPulse only uses the Python standard library, so `requirements.txt` contains no package yet. The command below is harmless now and becomes necessary in later labs:

```bash
python -m pip install -r requirements.txt
```

### 3. Run MarketPulse

Run the command **from the repository root**, because the data path `data/sample` is relative to the current directory:

```bash
python src/main.py
```

On some Linux systems, use `python3` instead of `python`.

Expected output :

```text
=== MarketPulse ===

Market Configuration
Period: 1 month
Interval: Daily

Instrument
AAPL - Apple Inc.
Observations : 21
First price: 250.00 USD
Last price: 266.20 USD

Benchmark
SP500 - S&P 500
Observations : 21
First price: 6600.00
Last price: 6742.00
```

### Troubleshooting

- `FileNotFoundError: ... data/sample/instruments.json`: the command was not run from the repository root. Go back to the root folder with `cd`, then run it again.
- `python: command not found`: use `python3` instead.

## Canonical runtime

Terminal:

```bash
python src/main.py
```

Dashboard, introduced in TD11:

```bash
python src/dashboard.py
```

These are the two canonical CORE runtime commands.

The instructor starter repository does not necessarily contain every later-stage student file on day one. Files appear progressively during the lab sequence.

## Installation

The starter TD01-TD02 path uses only the Python standard library.

Later labs add direct dependencies as required.

When `requirements.txt` contains the dependencies for the current stage:

```bash
python -m pip install -r requirements.txt
```

Typical later-stage dependencies include:

```text
yfinance
dash
plotly
```

The complete dependency model, including standard-library modules, transitive dependencies, Bloomberg environment rules and explicit CORE exclusions, is documented in:

[MarketPulse libraries and dependencies](docs/13_MARKETPULSE_LIBRARIES_AND_DEPENDENCIES.md)

Do not add packages that are not actually required by the implementation.

## Bloomberg teaching modes

The Bloomberg stage supports two authorized classroom modes:

```text
LIVE
or
APPROVED_SAMPLE
```

`LIVE` means the instructor-approved Bloomberg environment successfully returned data.

`APPROVED_SAMPLE` means the instructor fallback assets were used for mapping and normalization work.

Important:

```text
APPROVED_SAMPLE
!=
LIVE Bloomberg evidence
```

Instructor reference:

```text
docs/10_BLOOMBERG_INSTRUCTOR_REFERENCE.md
```

## Student Git workflow

The collaboration model is:

```text
one team
=
one shared fork
```

Team repository naming:

```text
<owner>/esilv-marketpulse-gXX-tYY
```

Typical contribution flow:

```text
feature branch
      |
      v
commit
      |
      v
push
      |
      v
Pull Request
      |
      v
review
      |
      v
merge
```

Start with:

- [Student onboarding](docs/01_STUDENT_ONBOARDING.md)
- [Git team workflow](docs/03_GITHUB_TEAM_WORKFLOW.md)
- [Contributing guide](CONTRIBUTING.md)

Canonical instructor repository:

```text
tawounfouet/esilv-marketpulse
```

## 18-hour learning path

The 12 TDs are organized into four pedagogical waves:

```text
WAVE 1 - Foundations - 3h
TD01 Bootstrap + Linux
TD02 Python + CSV / JSON

WAVE 2 - Git and Collaboration - 6h
TD03 Git Local Workflow
TD04 Branches + Merge
TD05 Remote Branch + Pull Request
TD06 Code Review

WAVE 3 - Comparison + Yahoo Finance - 3h
TD07 Data Normalization + Comparison
TD08 Yahoo Finance

WAVE 4 - Professional Integration - 6h
TD09 Bloomberg Introduction
TD10 Bloomberg Provider
TD11 Dash Dashboard
TD12 Integration + Release
```


## Assessment checkpoints

The checkpoint phases are different from the four pedagogical waves:

```text
Checkpoint A
TD01-TD04
Foundations
25% of the TD grade

Checkpoint B
TD05-TD08
Collaboration and Data
30% of the TD grade

Checkpoint C
TD09-TD12
Integration and Release
45% of the TD grade
```

The canonical evidence specification is:

[Checkpoint and evidence contract](docs/04_CHECKPOINTS_AND_EVIDENCE.md)

Screenshots complement Git history, execution and explanation. They do not replace them.

## Starter data

The repository includes illustrative educational sample data for:

```text
AAPL
SP500
```

The values are teaching data.

They are not certified historical market observations.

This keeps the first labs deterministic and inspectable before remote providers are introduced.

## Repository evolution

The repository intentionally does not expose the complete final architecture on day one.

```text
TD01-TD06
src/main.py

TD07
+ src/analytics.py

TD08
+ src/providers/yahoo_provider.py

TD09
+ docs/BLOOMBERG_FIELD_MAPPING.md

TD10
+ src/providers/bloomberg_provider.py

TD11
+ src/dashboard.py

TD12
release validation only
```

Target structure:

[Target repository structure](docs/05_TARGET_REPOSITORY_STRUCTURE.md)



## Security

Never commit:

```text
passwords
API keys
access tokens
SSH private keys
Bloomberg credentials
cloud credentials
billing information
session secrets
```

Do not copy another student's credentials.

Do not fabricate provider evidence when an external service is unavailable.


The common CORE still does not require:

```text
tests/
Dockerfile
GitHub Actions
Kubernetes
complex packaging
advanced CI/CD
advanced quantitative finance
```

Current active ADVANCED work is indexed from:

```text
docs/advanced/README.md
```

The lab-to-advanced availability map is maintained in:

```text
docs/labs/README.md
```

Instructor deep dives are indexed from:

```text
docs/instructor/deep-dives/README.md
```

Some advanced supports may exist with status:

```text
PENDING_EXTERNAL
```

Such supports are not activated as student exercises until their real delivery gate passes.

This README intentionally does not display CI, security, release or license badges because those contracts are not present in the CORE repository.


---

**Course:** MESIFI472326 - Python, Git, Linux  
**School:** ESILV - A4  
**Use case:** MarketPulse - Multi-Source Financial Market Data Dashboard
