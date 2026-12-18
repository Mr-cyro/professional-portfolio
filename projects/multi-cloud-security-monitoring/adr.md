# Architecture decision record: selective multi-cloud telemetry federation

**Status:** Proposed reference decision, not a deployed or approved production system.

## Context

An illustrative enterprise uses multiple clouds and requires consistent security monitoring, original evidence retention, a bounded export policy, and a clear incident-response authority. Native audit sources differ across providers. Collecting raw records globally may conflict with data protections, transfer costs, retention policy, or operating ownership.

## Decision

Retain authoritative records according to approved native evidence policy. Forward only approved event subsets or findings through narrowly scoped connectors into a shared security monitoring plane. Validate origin-side export policy and independently validate received data. Normalize against a versioned shared profile, preserve native evidence references, and keep production-changing response actions separately authorized.

## Alternatives

- Centralize all raw audit telemetry: simpler shared queries but potentially larger sensitivity, data residency and cost burdens.
- Keep fully separate cloud-native monitoring: reduced cross-boundary transfer, but incident correlation and consistent coverage require additional coordination.
- Selective federation: balances centralized detection with native evidence ownership, but requires mapping and connector lifecycle management.

## Consequences

The shared plane becomes a monitoring dependency and needs lag, availability, coverage, data-loss and quality monitoring. Investigators may need authorized native access for original evidence. Export approval and platform-specific evidence retention are explicit responsibilities. An approved production architecture would require deployment validation, a regional data inventory, review of service capabilities and costs, and documented incident/recovery runbooks.

## Revisit if

Data residency policy changes, telemetry costs become material, a provider deprecates a collection path, more sources require cross-cloud correlation, or evidence retrieval becomes operationally unacceptable. Evaluate actual measurements and legal/contractual requirements rather than assuming one pattern is universally preferable.
