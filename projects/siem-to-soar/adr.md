# ADR-003 — Separate planning from response execution

Status: proposed reference design.

Context: repeated and potentially inaccurate alerts must not trigger unreviewed disruptive changes.

Alternatives: manual runbook; fully automatic action; scoped planner with authorization-gated executor.

Decision: use a deterministic planner and separate response authority; this prototype only plans. Automatic triage is permissible within policy, while disruptive actions require explicit authorization tied to the action and resource.

Consequences: greater auditability and smaller blast radius; additional workflow latency, approval availability and durable state complexity. Revisit if volume, measured risk, proven controls, staffing and recovery capability justify different approval boundaries. Record policy owner and evidence before changing automation authority.
