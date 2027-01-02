# Editorial roadmap and publication ledger

## Cloud Security Engineering (4 installments)

Scope: from SIEM architecture through event data quality, controlled response automation and multi-cloud interoperability. Endpoint: design trade-offs across detection, response and governance. Next connected theme after completion: portable security policy and operational governance.

| Part | Topic | Difficulty | Format / platform | Prerequisite | Validation | Publication |
|---|---|---|---|---|---|---|
| 1 | [AWS Cloud SIEM](projects/aws-cloud-siem/README.md) | Intermediate | Reference architecture + Python; AWS | Basic cloud logging | 8 local tests; no cloud deployment | GitHub and [LinkedIn](https://www.linkedin.com/feed/update/urn:li:ugcPost:7534130363892211712), Dec 3, 2026 |
| 2 | [Security Event Normalization](projects/security-event-normalization/README.md) | Intermediate | Reference workflow + Python; portable / CloudTrail sample | Part 1 concepts, Python basics | 9 local tests; no cloud deployment, Dec 4, 2026 | GitHub and [LinkedIn](https://www.linkedin.com/feed/update/urn:li:share:7534655610051682304), Dec 4, 2026; sent status and one image verified |
| 3 | [From SIEM to SOAR](projects/siem-to-soar/README.md) | Advanced | Vendor-neutral reference workflow, JavaScript planner, ADR and incident report | Parts 1–2 | 12 isolated JavaScript checks passed; Node wrappers statically reviewed; no cloud deployment | GitHub and [LinkedIn](https://www.linkedin.com/feed/update/urn:li:share:7537217293190098945), Dec 11, 2026; sent status and one image verified |
| 4 | [Multi-Cloud Security Monitoring](projects/multi-cloud-security-monitoring/README.md) | Advanced | Reference architecture and governance; AWS, Azure, Google Cloud | Parts 1–3 | Official source review; local PNG render and full-size/mobile visual inspection; no cloud deployment | GitHub and [LinkedIn](https://www.linkedin.com/feed/update/urn:li:share:7539789991372169216), Dec 18, 2026; sent status and one image verified |

Series progression is sequential. No future publication dates or public URLs are asserted before confirmation.

## Policy as Code and Continuous Governance (4 installments)

Scope: requirements to versioned policy, practical validation, enforcement in delivery systems and continuous evidence and exceptions. Progression from foundational to advanced; no unverified deployment claims.

| Part | Topic | Difficulty | Format / platform | Prerequisite | Validation | Publication |
|---|---|---|---|---|---|---|
| 1 | [Policy as Code: From Written Requirements to Enforceable Controls](projects/policy-as-code-foundations/README.md) | Foundational | Vendor-neutral reference guide and diagram | None beyond basic security concepts | Official source review; JSON and SVG parse; PNG full/mobile review; no runtime or deployment | GitHub and [LinkedIn](https://www.linkedin.com/feed/update/urn:li:share:7542799331762905088), Dec 26, 2026 (Dec 25 slot); sent status and one image verified |
| 2 | [Open Policy Agent and Rego: Practical Policy Validation](projects/opa-rego-validation/README.md) | Intermediate | OPA / Rego reference walkthrough | Part 1 | Official source review; fixtures parsed; full/mobile visual review; no OPA execution | GitHub and [LinkedIn](https://www.linkedin.com/feed/update/urn:li:share:7545066172677804032), Jan 2, 2027 (Jan 1 slot); sent status and one image verified |
| 3 | Automated Security Guardrails in CI/CD and Kubernetes | Advanced | CI/CD and Kubernetes lab | Parts 1–2 | Planned | Planned |
| 4 | Continuous Compliance, Audit Evidence and Exception Management | Advanced | Reference architecture / evidence and governance | Parts 1–3 | Planned | Planned |
