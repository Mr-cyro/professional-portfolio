# Policy as Code: From Written Requirements to Enforceable Controls

**Policy as Code and Continuous Governance | Part 1 of 4** · Foundational reference guide · Maintainer: Curtis Mayes
Scheduled installment: December 25, 2026; recovered for publication December 26, 2026.


[Previous series: Multi-Cloud Security Monitoring](../multi-cloud-security-monitoring/README.md) | [Editorial roadmap](../../editorial-ledger.md)

## The problem

A written security policy might require that a production workload use approved regions, encrypt storage, and have an accountable owner. A human reviewer can check these conditions, but applying the same criteria manually to every change becomes hard to scale and difficult to reproduce.

Policy as code expresses a machine-evaluable subset of requirements as versioned rules. A policy engine evaluates structured input, and an enforcement point decides how to act on the result. This improves consistency, but a written requirement, an automated decision, and a deployed control are not the same thing.

![Lifecycle showing approved requirements, versioned policy and tests, candidate configuration evaluation, allow/deny enforcement and recorded decision evidence with controlled exception review.](architecture/policy-lifecycle.png)

*Figure 1. Reference policy decision, enforcement and evidence lifecycle. [Editable SVG](architecture/policy-lifecycle.svg).*

## From a requirement to a decision

Imagine a synthetic organization with a requirement: **new production object-storage configurations must explicitly enable encryption and must name an accountable owner.**

This is a deliberately simplified control example and not a claim that it satisfies any particular regulation or all encryption obligations.

| Layer | Example |
|---|---|
| Written requirement | Production object storage must use encryption and have an accountable owner. |
| Machine-readable input | Proposed environment, resource type, encryption flag, owner field. |
| Policy rule | For in-scope production object storage, require an explicit true encryption flag and a non-empty owner string. |
| Decision | Allow, deny with reasons, or not applicable (distinct from allow). Evaluation errors require review; do not interpret them as approval. |
| Enforcement | A continuous integration (CI) gate blocks or routes an in-scope change for review before deployment. |
| Evidence | Record the rule version, input reference, outcome, reason, and enforcement result. |

Note the different responsibilities: a policy author defines the rule; a policy engine evaluates inputs; an enforcement point implements the action; the accountable owner reviews exceptions and policy changes. A successful decision does not itself prove that a deployment occurred, that an encryption setting is effective at runtime, or that the organization is compliant.

## Tabletop exercise

Use the original [synthetic cases](examples.json) and [control mapping](control-mapping.md). No cloud resources, accounts, secrets or installations are required.

| Case | Input summary | Expected policy result |
|---|---|---|
| A | Production object storage, encryption true, owner set | Allow |
| B | Production object storage, encryption false, owner set | Deny: encryption |
| C | Production object storage, encryption true, owner blank | Deny: owner |
| D | Production object storage, encryption absent, owner set | Deny: encryption missing |
| E | Development object storage, encryption false | Not applicable to this rule; other policies may apply |
| F | Production object storage, malformed encryption value | Deny: invalid encryption value |

These expected outcomes follow the illustrative decision contract, not measurements or executed Open Policy Agent (OPA) tests. In production, deliberately define input typing, resource scope, unknown values, exceptions and precedence with other controls.

## Where the policy runs

- **Before deployment:** Evaluate infrastructure-as-code (IaC) plans or configuration in CI. Prevent invalid changes from proceeding.
- **At an enforcement point:** A Kubernetes admission controller or application authorization integration can enforce a policy decision. These are distinct contexts; a CI scanner is not a runtime authorization system.
- **After deployment:** Configuration monitoring can detect drift or controls that were bypassed; incident and remediation workflows address findings.

Open Policy Agent is one example of a policy engine. It uses the declarative Rego language to evaluate structured data and supports policy tests. A decision from OPA still needs an integration to enforce it. Alternative approaches include native cloud policies, platform-specific admission policies and simple validated checks where complexity does not justify a general policy engine.

National Institute of Standards and Technology (NIST) Open Security Controls Assessment Language (OSCAL) provides machine-readable formats for organizing information about controls, implementation and assessment. OSCAL and a runtime policy engine solve different problems; machine-readable assessment documentation is not automatically an enforcement rule.

## Governance and operations

- Assign owners to policy requirements, code approval, enforcement and evidence.
- Version rule and input schema; review changes and test positive, negative, missing-field and out-of-scope cases.
- Define handling for evaluator errors/unavailability, with risk-approved fail behavior appropriate to the context. A deployment gate can stop when a decision cannot be verified; availability-critical production systems need a documented, risk-reviewed fallback.
- Limit evidence to approved data; store a reference to protected inputs rather than dumping sensitive configurations into logs.
- Require exceptions to be scoped, justified, time-limited, authorized and traceable. Avoid permanent blanket exemptions.
- Monitor false positives, exception age, policy coverage, decision latency, enforcement failures and actual deployed-state drift. Baseline before setting targets; no operational metrics are claimed here.

## Review and takeaway

Use the [review checklist](review-checklist.md) to discuss this design with a platform or governance team.

A policy-as-code program is not simply a collection of scripts. Its value depends on precise requirements, consistent decisions, effective enforcement, evidence and accountability. Part 2 introduces OPA and Rego with practical policy validation.

## Sources and scope

Official technical references reviewed December 26, 2026:

- [Open Policy Agent documentation](https://www.openpolicyagent.org/docs)
- [OPA policy language (Rego)](https://www.openpolicyagent.org/docs/policy-language)
- [OPA policy testing](https://www.openpolicyagent.org/docs/policy-testing)
- [NIST OSCAL overview](https://pages.nist.gov/OSCAL/)

Original educational reference guide and synthetic cases; no cloud deployment, policy engine execution, or regulatory attestation. The original vector figure was rendered to PNG and inspected at full and mobile-feed sizes. No third-party imagery or vendor logos are used in the vendor-neutral lifecycle.

[Continue to Part 2: Open Policy Agent and Rego](../opa-rego-validation/README.md).
