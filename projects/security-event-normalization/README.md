# Security Event Normalization: From Raw Logs to Reliable Detections

Cloud Security Engineering | Part 2 of 4 | Intermediate | December 4, 2026

Maintained by Curtis Mayes.

A SIEM (Security Information and Event Management) platform depends on the quality of the events it receives. This local reference implementation demonstrates how to turn synthetic AWS CloudTrail management events into a consistent, small set of detection-ready fields. It continues [Part 1: AWS Cloud SIEM](../aws-cloud-siem/README.md).

![Reference workflow: source events are retained in a restricted raw archive, parsed, validated, deduplicated, and delivered to detection; invalid records are routed to quarantine.](architecture/event-pipeline.png)

*Figure 1. Security event normalization and validation workflow.*

## Why normalization matters

A detection rule shouldn't need to interpret a different timestamp format or success convention every time a new event source is introduced. A normalized event is a derived representation, not a replacement for the original evidence. Preserve the source, keep its provenance and schema version, and document the mapping.

| CloudTrail field | Local field | Handling |
|---|---|---|
| eventID | event_id | Required; unique ID for the event |
| eventTime | timestamp | Required; convert timezone-aware timestamp to UTC |
| eventSource | service | Required |
| eventName | action | Required |
| errorCode, errorMessage, responseElements | outcome | Explicit failure or ConsoleLogin result; otherwise unknown |

This is a purpose-built teaching schema, not an implementation of the Open Cybersecurity Schema Framework (OCSF) or OpenTelemetry.

## Run the reference implementation

Prerequisites: Python 3.11 or newer, a terminal, and a local copy of this project. No packages, cloud account, credentials, network requests, or infrastructure are required. Use only the supplied synthetic records.

```bash
git clone https://github.com/Mr-cyro/professional-portfolio.git
cd professional-portfolio/projects/security-event-normalization
python -m unittest -v
python normalize.py sample-events.json
```

On a system with Python installed as python3, substitute python3 for python.

Compare the output with [expected-output.json](expected-output.json). The five supplied input records yield three accepted events, one exact duplicate, and one quarantined record with reason invalid_timestamp. Among the accepted events, one is a successful sign-in, one a failed sign-in, and one has an unknown outcome. The second event is normalized from an explicit UTC offset.

A duplicate is recognized using the event ID plus the canonical JSON representation. Conflicting content for the same ID is quarantined, not counted as a second accepted event. CloudTrail's sharedEventID is a correlation identifier, not a substitute for eventID. AWS documents that cross-account copies can share sharedEventID while retaining separate eventIDs.

The code classifies explicit errors as failures and handles ConsoleLogin success/failure separately. Absence of an error is not treated as proof of success. Other API operations require reviewed, event-specific mappings.

## Design decision: preserve raw evidence and normalize separately

Context: detection and investigation need consistency, but incident reconstruction needs the original data. Alternatives are querying source formats directly, transforming and overwriting source records, or maintaining separate raw and derived records.

Decision: use a separate normalized stream. This increases storage and mapping maintenance, but allows replay when mappings change and preserves original evidence. In production, use versioned schemas, durable checkpointing, event-time versus ingestion-time tracking, event-specific outcome mappings, and a retention policy. Revisit the schema when source coverage, consumer requirements, or interoperability needs change.

Identity and access management (IAM) is an authorization layer, not an inline event processor. Collectors should write to the raw archive without broad read access; processing workloads should read only authorized source partitions and write only normalized records or restricted quarantine entries. Detection consumers should read only the derived dataset, while authorized incident responders receive separately controlled access to the raw archive. The conceptual diagram depicts the data path, not deployed identities.

An allowlist limits what the example exports; it is not anonymization. A real pipeline must separately review the contents of allowed fields, redact sensitive values, govern access and retention, and protect raw records. Never publish operational logs or identifiers.

## Validation and limits

Validated locally on December 4, 2026 with Python 3.13.5: all nine unit tests passed; the supplied five-record input produced the checked-in expected output. Tests cover outcome semantics, timezone conversion, malformed input, duplicate detection, conflict quarantine and field allowlisting.

The prototype uses a bounded local list and in-memory deduplication; it is not production-grade streaming ingestion. It assumes well-formed JSON input at the file level, has no durable quarantine store, no distributed deduplication, no schema registry, no metrics exporter and no deployed IAM policy. Malformed file-level JSON fails before record processing. No AWS deployment, production telemetry or performance benchmarking was performed.

For production, monitor rejected/received ratio, duplicate/received ratio, processing lag, unknown-outcome ratio, schema version distribution and replay success. Establish thresholds using a representative baseline; do not assume universal limits. Quarantine must preserve restricted provenance without printing sensitive data.

Troubleshooting: verify the working directory and Python interpreter if imports fail; compare the sample's timezone offsets if timestamps differ; check for nonidentical records sharing an event ID if conflicts occur. Remove local generated __pycache__ files if desired. No cloud cleanup is required. Additional cloud cost: $0.

## Schema alternatives

| Approach | Suitable when | Trade-off |
|---|---|---|
| Small local schema | Learning or tightly scoped prototypes | Manual mappings and limited interoperability |
| OCSF | Multi-source security event interoperability | Requires mapping to appropriate event classes, profiles and versions |
| OpenTelemetry logs model | General application and infrastructure telemetry | Security-specific semantic mapping remains necessary |

## References

- [AWS CloudTrail record contents](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html)
- [AWS CloudTrail log file examples](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-examples.html)
- [OCSF](https://ocsf.io/)
- [OpenTelemetry logs data model](https://opentelemetry.io/docs/specs/otel/logs/data-model/)

Original workflow diagram and synthetic examples. No third-party diagram assets included. Source references checked December 4, 2026.

Previous: [AWS Cloud SIEM](../aws-cloud-siem/README.md). Next planned: From SIEM to SOAR, with approval-controlled response orchestration. See the [series ledger](../../editorial-ledger.md) for status.
