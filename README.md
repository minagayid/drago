# DRAGO - Distributed Reasoning Agent for Generative Operations

[Run DRAGO](#run) · [Explore the architecture](#architecture) · [Find the implementation](#code)

AI website engineering platform. Produces an inspectable, deterministic site plan using theme/plugin ecosystems instead of generating thousands of lines of code.

![DRAGO quick reference showing how to preview a website plan](docs/previews/quick-reference.jpg)

*Quick reference · Save [the interactive guide](docs/previews/guide.html) and open it locally to copy the example. Follow the setup steps below first.*

## Compare plans before building

```mermaid
flowchart LR
    A["Clinic brief"] --> B["Site plan"] --> C["Theme selection"]
    B --> D["Plugin mapping"]
    style A fill:#16324f,stroke:#16324f,color:#fff
    style C fill:#d1fae5,stroke:#0f766e,color:#134e4a
```

Run `python drago.py dry-run --brief "Dental clinic website"` and inspect the proposed pages. Repeat with a request for a contact page and compare the plans. A plan does not publish a site.

## Mission

Turn "I need a dental clinic website" into: site architecture, theme selection, plugin mapping, hosting config, security hardening, SEO setup — without writing custom PHP/CSS unless unavoidable.

## Architecture

7-layer planning pipeline:
- Requirement Agent: business → required features
- Site Architect: pages, navigation, user journeys
- Theme Agent: theme scoring & selection
- Plugin Agent: requirement → vetted plugin mapping
- Deployment Agent: DNS, SSL, hosting, staging
- SEO Agent: schema, keywords, metadata, sitemap
- Security Agent: firewall, malware scan, backups, login protection

The current implementation is offline and deterministic. It creates a reviewable
plan and a truthful deployment dry-run; it does not select a hosting provider,
use credentials, or publish a site.

## Run

```bash
python drago.py --help
python drago.py build --brief "Dental clinic website"
python drago.py dry-run --brief "Dental clinic website"
python -m unittest discover -s tests -v
```

The `dry-run` command wraps the same plan under `plan` with `status=dry_run`
and an empty `side_effects` list. The deployment step stays blocked until
a hosting adapter is implemented and its prerequisites are met. No command
publishes a site. Use public business information only.

## Code

```python
from agents.orchestrator import Orchestrator
from agents.deploy import SiteDeployer

plan = Orchestrator().run("Dental clinic website")
deploy = SiteDeployer(plan)
result = deploy.apply()  # dry-run; returns status=dry_run
```

## Stack

- Python 3.11+
- The offline planner uses the Python standard library. `requirements.txt` currently lists no additional packages.
