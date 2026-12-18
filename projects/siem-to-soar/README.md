# From SIEM to SOAR: Engineering Controlled Incident Response Automation

**Cloud Security Engineering | Part 3 of 4** · Advanced reference implementation · Maintainer: Curtis Mayes · December 11, 2026

[Part 1: AWS Cloud SIEM](../aws-cloud-siem/README.md) | [Part 2: Security Event Normalization](../security-event-normalization/README.md) | [Series roadmap](../../editorial-ledger.md)

## Why this matters

A Security Information and Event Management (SIEM) system collects and analyzes security telemetry. Security Orchestration, Automation and Response (SOAR) coordinates the next steps, often by combining alerts, case management, enrichment and playbooks. The overlap varies by product. Automation is most valuable when its authority is bounded: opening a case is not the same as disabling an account or isolating a production host.

NIST SP 800-61 Rev. 3 frames incident response within cybersecurity risk management. The workflow below is an original educational design, not a NIST-mandated architecture.

## Scenario: a security operations center receives repeated identity alerts

A synthetic identity alert is rated high, a low-priority endpoint alert arrives, and a retry delivers the identity alert again. A conflicting severity arrives for the same ID. The team needs one reviewable case per alert, must not silently ignore changed evidence, and must not allow a detection rule to directly change production access.

![Controlled SOAR workflow: alerts enter validation and deduplication; low-risk triage and analyst review converge on case evidence, with scoped identities.](architecture/soar-workflow.png)

*Figure 1. Reference SOAR decision workflow. The editable original vector diagram is [here](architecture/soar-workflow.svg).*

### Data contract and workflow

The prototype consumes a deliberately small, synthetic alert contract, not a vendor-specific schema or a claim of compatibility with Part 2's output. A real adapter would map normalized events into findings, assign stable IDs and severity with a documented rule/version, and retain references to the raw evidence. Never infer severity from missing evidence.

| Stage | Behavior |
|---|---|
| Ingress | Accept a JSON array of alert records with exactly alert_id, kind and severity |
| Validation | Allowlisted synthetic IDs, kinds and severity; malformed inputs yield a generic quarantine result |
| Deduplication | Same ID and same content produces duplicate status; changed content produces conflict_review |
| Policy | Low/medium: plan triage; high/critical: analyst review |
| Evidence | Return structured decision records; no remote calls, permissions or response actions |

An alert is a signal, not proof of compromise. Severity in this toy is supplied by the synthetic producer; it is not a calibrated risk score. In production, enrich with asset criticality, identity context, confidence and incident history. Conflict review should reconcile updates rather than overwrite original evidence.

## Local reference exercise (no deployment)

Prerequisite: an existing Node.js 22+ runtime, shell and a checkout of this public portfolio. No npm packages, credentials, network access, paid service or dedicated lab needed. No installation or cloud account is required for reading the guide.

From this project directory:

```sh
node demo.mjs
node test.mjs
```

Expected demo output is in [expected-decisions.json](expected-decisions.json). The six inputs produce two triage/review candidates of different severity plus one additional medium triage candidate, one duplicate, one conflict and one quarantine: specifically 2 triage_planned, 1 analyst_review, 1 duplicate, 1 conflict_review, 1 quarantined. No external actions occur. Expected test output: PASS: 12 checks.

Try changing a synthetic severity or inserting an extra field and rerun. Test scope: the same pure JavaScript planner and 12 assertions were executed in an isolated JavaScript runtime on December 11; the Node CLI wrappers were statically reviewed, not executed in Node. There was no cloud deployment, live incident, paid compute, or integration test. No performance claims. The included expected decisions were produced by the tested planner.

Troubleshooting: if node is missing, use the JSON output and tabletop exercise instead. If a syntax/import error occurs, check the .mjs extension and run from the project folder. If a real input does not conform, do not weaken validation; implement a reviewed adapter. Repeated runs intentionally rebuild in-memory state; no cross-process durability is promised. Cleanup: the demo writes only stdout, so no resources need deletion.

## Production architecture and IAM

Separate ingestion identity (append input), planner identity (read alert and write proposed case), analyst identity (review, authorize), and a narrowly scoped responder identity (execute only approved action against approved resource). The prototype implements none of these production identities or actual actions. The approval must bind incident, action, resource, parameters, reviewer, expiry and policy version; require independent authorization for disruptive actions and verify authorization again at execution. Never grant the planner responder privileges.

Use a durable unique key and transactional decision/outbox record to handle retries; store original evidence separately with access controls and retention. Make the executor idempotent; observe failures, set bounded retries and timeouts, route unresolved tasks to a dead-letter queue, and preserve a manual fallback. Use rate limits, scoped concurrency, circuit breakers, and a kill switch. Audit logs must record decisions and outcomes without dumping secrets or personal data. Protect case data according to classification and retention requirements. Validate the approval and rollback procedure before enabling real response.

| Approach | Strength | Tradeoff |
|---|---|---|
| Manual runbook | Clear human judgment; low initial integration burden | Repetitive triage and inconsistent turnaround |
| Vendor-native orchestration | Native connectors and permissions | Service costs, platform dependencies and integration scope |
| Portable orchestration | Policy and adapters can be shared | Requires ownership of runtime, identity, durability and reliability |

Microsoft Sentinel supports automation rules and playbooks; its permissions distinguish the ability to configure automation from permissions to run playbooks. AWS Automated Security Response uses playbooks and Systems Manager Automation for supported remediations. These are product examples, not identical services. A real implementation may incur charges; this exercise does not deploy them.

## Workday deliverable: incident triage record

Use [case-report.md](case-report.md) for a tabletop exercise and [decision record](adr.md) for architecture review. For engineering, discuss the adapter, durable idempotency and failure states. For management, explain blast radius, time to review, false-positive cost, unresolved cases and accountability. For a customer, explain impact, response expectations and escalation; do not promise containment before it is verified.

Candidate production measures: median and 95th-percentile time from alert arrival to triage, duplicate suppression ratio with defined denominator, analyst-review backlog, policy-denied actions, failed executions, and time to restore. Establish a baseline before setting targets. No measured SOC results are asserted here.

## Interview checkpoints

- Why is deduplication not the same as ignoring an updated alert? Same identity and different evidence may require re-evaluation.
- Why separate the planner and executor? A compromised alert feed or rule should not directly obtain production change permissions.
- Why not automate all high-severity actions? Severity alone does not establish confidence, business impact, authorization or reversible containment.
- What if case creation fails? Persist an outbox entry, retry within policy, then escalate; don't report a successful case until confirmed.

## Sources (reviewed December 11, 2026)

- [NIST SP 800-61 Rev. 3, April 2025](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [Microsoft Sentinel automation rules](https://learn.microsoft.com/en-us/azure/sentinel/automate-incident-handling-with-automation-rules)
- [Microsoft Sentinel playbook authentication](https://learn.microsoft.com/en-us/azure/sentinel/automation/authenticate-playbooks-to-sentinel)
- [AWS Automated Security Response](https://docs.aws.amazon.com/solutions/automated-security-response-on-aws/)

Next installment: [Multi-Cloud Security Monitoring](../multi-cloud-security-monitoring/README.md). See the series roadmap for verified publication status.

Original reference materials. No third-party assets or dependencies are redistributed. Portfolio maintainer: Curtis Mayes. No separate license is asserted here; consult the repository's license status before reuse.
