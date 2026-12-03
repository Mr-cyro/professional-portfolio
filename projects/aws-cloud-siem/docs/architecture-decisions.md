# Architecture decisions

## Retain raw logs separately from the search index
S3 is the archive; OpenSearch is the searchable working set. This improves replay and retention flexibility but requires lifecycle and access policies.

## Buffer object notifications
SQS decouples log delivery from parsing. It adds queue operations and monitoring, but absorbs spikes and supports retries. Use deterministic IDs and partial-batch handling to avoid duplicate indexing.

## Separate detection from remediation
This SIEM alerts analysts rather than changing cloud resources. A SOAR integration could be added separately with approval gates.
