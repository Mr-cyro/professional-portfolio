# AWS Cloud SIEM: From Logs to Actionable Findings

Collecting logs is easy. Turning them into something a security analyst can actually investigate is the hard part.

This project explores how a cloud-native Security Information and Event Management (SIEM) architecture can centralize audit and network logs, detect suspicious activity, and give analysts a searchable view of what happened. A small Python prototype demonstrates three detection rules using synthetic CloudTrail events.

**Level:** Intermediate · **Format:** Reference architecture + detection prototype · **Cost incurred:** $0

## Architecture

![AWS SIEM reference architecture](architecture/aws-siem.svg)

*Figure 1. Centralized AWS security log ingestion, detection and alerting.*

| Stage | AWS service | Responsibility |
|---|---|---|
| Collect | CloudTrail / VPC Flow Logs | Audit events and network metadata |
| Retain | Amazon S3 | Encrypted source logs with retention controls |
| Buffer | Amazon SQS | Queue notifications and absorb ingestion spikes |
| Transform | AWS Lambda | Read objects, normalize records, batch index writes |
| Analyze | Amazon OpenSearch Service | Search, Security Analytics detectors and alerting |
| Notify | Amazon SNS | Deliver selected alerts to the security team |
| Observe | Amazon CloudWatch | Monitor processing errors, backlog and duration |
| Authorize | AWS IAM | Scope service roles, resource policies and analyst access |

SQS carries object notifications, not complete logs. The processor retrieves objects from S3, transforms records and writes to OpenSearch. Use a private domain with scoped IAM permissions and compatible domain access controls. CloudTrail and flow logs need separate parsers and index mappings.

## What can the SIEM detect?

| Detection | Rule | Severity |
|---|---|---|
| Repeated console login failures | Three failures for the same principal and IP within five minutes | Medium |
| Audit logging changed | Successful StopLogging or DeleteTrail | High |
| Root console login without MFA | Successful root sign-in with MFAUsed = No | Critical |

These are small, explainable demonstration rules, not a comprehensive detection policy. The failed-login rule is stateful; an OpenSearch implementation would need a suitable aggregation or correlation monitor.

## Run the detection prototype

No AWS account or third-party Python package is needed. From the project directory:

```bash
python -m unittest discover -s tests -v
python src/detect.py examples/cloudtrail.json
```

The first command checks rule behavior. The second reads eight synthetic audit events and emits structured findings. The dataset uses documentation-only IP addresses and placeholder account identifiers.

![Detection overview](evidence/detection-overview.svg)

*Figure 2. Detection overview from the synthetic CloudTrail dataset.*

The prototype found three suspicious patterns; eight local tests passed. A finding is a signal to investigate, not proof of compromise. See [test summary](evidence/tests.txt) and [findings JSON](evidence/findings.json).

## Investigating a finding

Start with the actor, IP address and timestamp. Retrieve original CloudTrail records by event ID, inspect adjacent API calls and identity context, and pivot into VPC Flow Logs for network context. Confirm whether activity was authorized before escalating. Preserve original records and document the decision.

## AWS implementation roadmap

1. Configure an organization trail (where authorized) and VPC Flow Logs delivery to an encrypted central S3 archive. Use separate prefixes and verify producer bucket policies.
2. Set up S3 object-created notifications to a standard SQS queue. Scope the queue policy to the source bucket and account; configure a dead-letter queue, visibility timeout and retry handling.
3. Deploy a Lambda processor with scoped S3, SQS and OpenSearch access, private network connectivity where needed, parsing and bulk indexing. Use deterministic document IDs, partial-batch failure handling and quarantine for malformed data.
4. Configure separate OpenSearch indexes, mappings and retention policies. Create Security Analytics detectors for supported log types; verify field mappings, select rules and configure alerting. Test stateful time-window detection separately.
5. Configure an SNS notification channel and approved recipients, plus CloudWatch alarms for ingestion errors, queue age, dead-letter messages and domain health.

These are design-level steps, not a ready-to-apply cloud deployment. AWS infrastructure can incur charges; no cloud resources are required or created by this project.

## Identity and access management

Use a dedicated Lambda execution role scoped to the ingestion queue, source log prefix, destination index and its own logging resources. Resource policies authorize producer delivery and cross-account access; KMS key policies and permissions must match encryption design. Analysts use federated least-privilege roles mapped to OpenSearch fine-grained access controls. Separate ingestion, analyst and administrator permissions. IAM authorizes interactions rather than processing events.

## Operational considerations

- **Security:** isolate the domain, encrypt transport and storage, separate privileges.
- **Reliability:** retain raw logs, bound retries, quarantine malformed records and handle at-least-once delivery.
- **Cost:** retention, indexing volume, domain capacity and queries drive spend. Separate hot data from long-term archives.
- **Detection quality:** tune against a baseline, account for incomplete logs and investigate false positives.

See [architecture decisions](docs/architecture-decisions.md).

## Scope and validation

The offline detector and tests were executed against synthetic data. The architecture is a proposed AWS deployment. No AWS environment, native OpenSearch detectors, notification delivery or VPC Flow Logs parser was deployed or tested. Architecture symbols are original vector reconstructions based on AWS visual references, rather than the official icon asset package.

## References

- [AWS centralized logging with OpenSearch](https://docs.aws.amazon.com/solutions/latest/centralized-logging-with-opensearch/service-log-analytics-pipeline.html)
- [OpenSearch Service Security Analytics](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/security-analytics.html)
- [AWS architecture icon reference](https://aws.amazon.com/architecture/icons/)

---

Portfolio owner: Curtis Mayes · AI-assisted reference material
