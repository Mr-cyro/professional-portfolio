# Multi-Cloud Security Monitoring: AWS, Azure and Google Cloud

**Cloud Security Engineering | Part 4 of 4** · Advanced reference architecture and governance · Maintainer: Curtis Mayes · December 18, 2026

[Part 1: AWS Cloud SIEM](../aws-cloud-siem/README.md) | [Part 2: Security Event Normalization](../security-event-normalization/README.md) | [Part 3: SIEM to SOAR](../siem-to-soar/README.md) | [Series roadmap](../../editorial-ledger.md)

## The problem

An enterprise operating applications across AWS, Microsoft Azure and Google Cloud needs consistent security visibility, but the platforms don't produce identical audit records. Collecting everything in one place can also create avoidable ingestion, transfer and retention costs, widen the sensitive-data boundary, and complicate evidence ownership.

The objective of this reference architecture is a common security monitoring and incident-triage plane without requiring every original record to leave its native environment. This is a *proposed* architecture for a hypothetical organization, not a deployed environment or a claim of tested interoperability.

![Three native cloud trust boundaries: AWS CloudTrail to Security Lake, Azure Activity Log to Event Hubs, and Google Cloud Audit Logs to Pub/Sub; scoped connectors forward approved events to filtering, normalization, SIEM correlation, and authorized human response and governance reporting.](architecture/multi-cloud-monitoring.png)

*Figure 1. Federated telemetry collection with a shared analytics plane. Source records remain subject to native retention policy; only authorized event subsets cross boundaries. [Editable SVG](architecture/multi-cloud-monitoring.svg) | [Icon provenance and notices](architecture/ASSET-NOTICES.md).*

## Native collection and routing

| Provider | Example audit source | Collection / transport | Export and evidence boundary |
|---|---|---|---|
| AWS | Selected CloudTrail management events | Amazon Security Lake, which converts supported AWS log sources to Open Cybersecurity Schema Framework (OCSF) records | A source-scoped subscriber can consume data; use approved regional retention, source selection and a local export-policy adapter as necessary |
| Azure | Azure Monitor Activity Log (management-plane operations) | Diagnostic settings to Azure Event Hubs | Export approved categories and filter within the authorized cloud boundary where further minimization is required; keep originals through native retention and separately configured archival if needed |
| Google Cloud | Cloud Audit Logs | Cloud Logging Log Router sink to Pub/Sub | Filter at the sink; use a narrowly scoped consumer and separately authorized log retention |

This is not a complete inventory of available telemetry. Azure Activity Log is not a substitute for Microsoft Entra sign-in/audit logs or resource logs. CloudTrail event coverage depends on configured event types and supported sources. Google Cloud audit log coverage and routing depend on log type, service, configuration and applicable workload restrictions. Include identity, application, endpoint and network telemetry only when needed and approved for the use case.

Security Lake provides data access and query access subscriber modes; Event Hubs and Pub/Sub are message transports, not interchangeable security data lakes. The diagram abstracts connector and adapter implementations. It does not imply that these services are plug-compatible or that the shared plane automatically receives every event.

## Cross-cloud data contract

Before approving export, document each source's owner, collection coverage, region, allowed event categories and fields, classification, expected event volume, retention and permitted destinations. Apply filtering and redaction *before* crossing the approved boundary. The shared ingestion layer independently validates incoming data; it is not a substitute for origin-side minimization.

Normalize selected events into a versioned common schema, such as a defined OCSF profile or a documented internal schema. AWS Security Lake already produces supported OCSF event classes, but those still need mapping/version checks against the selected profile. Azure and Google Cloud records require mappings and validation. Preserve native provider/event identifiers, event and collection times, source provenance, outcome, and a permitted reference to original evidence. Do not silently map missing fields into false values or assume a shared identity identifier means the same principal across providers.

Example tabletop event (synthetic, not a vendor payload):

| Field | Illustrative value |
|---|---|
| Provider | Azure |
| Native event ID | example-event-001 |
| Event class | Resource management activity |
| Action | Hypothetical configuration update |
| Outcome | Success |
| Source evidence | Synthetic reference only |
| Mapping version | example-v1 |

The security information and event management (SIEM) layer correlates approved events, not necessarily every raw log. Keep the response path separate from collection: case creation, prioritization, and human approval should not grant the monitoring plane permissions to alter cloud resources. Part 3 discusses controlled response.

## Architecture decision: central, federated, or hybrid?

| Pattern | Benefits | Limitations |
|---|---|---|
| Centralized raw telemetry | Straightforward cross-source investigation and shared retention | Greater transport, storage and data exposure; data residency and egress must be evaluated |
| Fully federated | Raw records remain near their source; cloud owners retain local control | Cross-cloud query, correlation and incident coordination can be more difficult |
| Hybrid / selective federation (proposed) | Shared detections and investigation context, with native evidence retained | Requires approved export rules, schema adapters, duplicate handling and reliable ownership across teams |

Choose the design based on evidence requirements, permitted destinations, expected data volumes, detection coverage and the SOC's operational model. A local-only workload or stricter jurisdiction may require fully federated queries or sending aggregate findings instead of event records. See the [architecture decision record](adr.md).

## Operational and governance requirements

- **Identity:** Use separate read-only producer/consumer or subscriber identities, scoped to approved sources, regions and topics. Keep response identities separate and require authorization for changes.
- **Reliability:** Define collection-lag and end-to-end ingestion targets; monitor missing sources, parsing failures, delayed events and the connector backlog. Use bounded retry and quarantine with restricted access; reconcile duplicates and late arrivals.
- **Data protection:** Classify data, restrict fields and destinations, protect records in transit and at rest, preserve source evidence according to native policy, and review retention and deletion. Validate jurisdictional and contractual requirements before export.
- **FinOps:** Measure accepted events, transferred data volume, ingestion/storage volume, retention, query usage, and cross-cloud transport. Model the baseline and alternatives using actual platform pricing before deployment; the illustrative architecture does not claim savings.
- **Governance:** Assign a source owner, monitoring-plane owner, data steward and response authority. Maintain an approved connector inventory, mapping version history, change review, evidence access log, and rollback/runbook. Review coverage and exception handling with stakeholders.
- **Production safety:** A cloud design must demonstrate loss detection, validated mappings, authorized source coverage, retention, access controls and degraded-mode operation before rollout. Do not use inferred security outcomes as evidence of compliance.

## Zero-cost tabletop validation

No cloud accounts, credentials, production endpoints, deployment or paid services are needed for this discussion. Use the synthetic event above and the decision matrix to complete an architecture review.

1. Identify its source owner and whether the event is allowed to cross the boundary.
2. Trace its path through the connector, normalization, detection and case records.
3. Describe how an unmapped field or failed transport is handled without misreporting success.
4. Demonstrate where an authorized investigator would retrieve the original evidence.
5. Explain which team approves any disruptive response and what happens if the shared SIEM is unavailable.

Suggested acceptance checklist: the design documents authorized source categories, export minimization, native record retention, schema mapping, connector scope, data residency, cost measures, operational ownership and human response authorization. These are design acceptance criteria, not completed production tests.

## Validation and limitations

The reference design and technical claims were reviewed against the provider documentation below on December 18, 2026. The six vendor service icons were sourced from the documented icon mirror; their source Git blob identifiers were checked, and the original graphical paths were preserved. The SVG is locally rendered to a 1600-pixel-wide PNG; full-size and mobile-feed previews were visually inspected. No actual cloud service, cloud connection, query, SIEM integration, or security test was executed. No operating cost or performance result is claimed.

This publication is AI-assisted, with Curtis Mayes as the portfolio maintainer.

## Sources

- [AWS: collecting data from AWS services in Security Lake](https://docs.aws.amazon.com/security-lake/latest/userguide/internal-sources.html)
- [AWS: subscriber management in Security Lake](https://docs.aws.amazon.com/security-lake/latest/userguide/subscriber-management.html)
- [Microsoft: Azure Monitor Activity Log](https://learn.microsoft.com/en-us/azure/azure-monitor/platform/activity-log)
- [Microsoft: configure Azure Activity Log export](https://learn.microsoft.com/en-us/troubleshoot/azure/azure-monitor/activity-logs/config-export/configuring-azure-activity-log-export-comprehensive-guide)
- [Google Cloud: Cloud Audit Logs](https://docs.cloud.google.com/logging/docs/audit/)
- [Google Cloud: configure log sinks](https://docs.cloud.google.com/logging/docs/export/configure_export_v2)
- [Open Cybersecurity Schema Framework](https://ocsf.io/)

This completes the four-part Cloud Security Engineering editorial series upon verified publication. The next connected theme is portable security policy and operational governance.

Original educational reference material. Vendor marks are used solely to identify the services depicted; see asset notices for icon sources and applicable terms.
