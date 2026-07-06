# DRAGO - Distributed Reasoning Agent for Generative Operations

AI website engineering platform. Builds production-ready sites using theme/plugin ecosystems instead of generating thousands of lines of code.

## Mission

Turn "I need a dental clinic website" into: site architecture, theme selection, plugin mapping, hosting config, security hardening, SEO setup — without writing custom PHP/CSS unless unavoidable.

## Architecture

7-stage multi-agent pipeline. Each agent reads the shared build context
(the accumulated decisions of earlier stages), emits a reasoning trace, and
writes its output back for downstream agents. A stage failure degrades the
build to `partial` instead of aborting it, so runs stay inspectable.

```text
brief -> Requirement -> Architect -> Theme -> Plugin -> Deployment -> SEO -> Security -> plan + trace
```

Agents (see `agents/`):
- Requirement Agent: business → required features
- Site Architect: pages, navigation, user journeys
- Theme Agent: theme scoring & selection
- Plugin Agent: requirement → vetted plugin mapping
- Deployment Agent: DNS, SSL, hosting, staging
- SEO Agent: schema, keywords, metadata, sitemap
- Security Agent: firewall, malware scan, backups, login protection

## Run

```bash
python drago.py --help
python drago.py build --brief "Dental clinic website"          # human-readable reasoning trace
python drago.py build --brief "Dental clinic website" --json   # full machine-readable plan
```

## Test

```bash
python -m unittest discover -s tests -v
```

## Code

```python
from agents.orchestrator import Orchestrator
from agents.deploy import SiteDeployer

result = Orchestrator().run("Dental clinic website")
result["plan"]        # per-agent decisions keyed by stage
result["trace"]       # reasoning steps for every stage

deploy = SiteDeployer(result["plan"]["deployment"])
deploy.apply()
```

## Stack

- Python 3.11+
- Dependencies: see requirements.txt
