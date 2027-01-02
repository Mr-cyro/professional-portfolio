# Open Policy Agent and Rego: Practical Policy Validation

**Policy as Code and Continuous Governance | Part 2 of 4** · Intermediate reference walkthrough · Maintainer: Curtis Mayes

January 1, 2027 installment, recovered January 2. [Part 1: From Written Requirements to Enforceable Controls](../policy-as-code-foundations/README.md) · [Series roadmap](../../editorial-ledger.md)

## Objective

Translate the synthetic production-storage requirement from Part 1 into a small, reviewable decision contract using Open Policy Agent (OPA) and its declarative policy language, Rego. Separate policy evaluation, enforcement and assurance. This is a local reference walkthrough with executable example source and expected results, not a deployed or runtime-tested system.

![Sequence showing a candidate JSON configuration sent from a build gate to OPA, which evaluates versioned Rego and returns a decision; the gate then blocks or permits progression and records evidence.](architecture/decision-sequence.png)

[Editable diagram](architecture/decision-sequence.svg)

## The requirement and contract

For this deliberately narrow demonstration, accept only production object-storage records with encryption explicitly set to the JSON boolean true and a nonblank accountable owner. All other input is denied by this example gate, including out-of-scope inputs. In a broader system use explicit applicability and controlled routing rather than treating out-of-scope changes as universally noncompliant.

The candidate record is an illustrative normalized contract, not an actual AWS, Azure or Google Cloud resource schema. The build system must authenticate its source, verify provenance and schema, and bind the eventual change to the reviewed artifact. A decision evaluates the input supplied; it does not prove that deployed storage is encrypted.

- **Policy decision point:** OPA evaluates the versioned rule and structured input.
- **Policy enforcement point:** the calling build gate permits only an explicit true result; false, undefined, malformed output or errors stop progression for review.
- **Evidence:** record artifact digest, policy revision, decision, enforcement outcome and test status without collecting sensitive inputs.

## Review and reproduce locally

Prerequisites: a locally approved OPA 1.x CLI (check the binary version using `opa version`); no credentials, cloud account, external API or billable resources. Use the official [installation guidance](https://www.openpolicyagent.org/docs). The example uses Rego v1 syntax. Document the exact approved binary version and digest in your local evidence; no dependency download is performed by this package.

From this project directory:

```sh
opa version
opa check --strict policy.rego policy_test.rego
opa test policy.rego policy_test.rego -v
opa eval --format=pretty --data policy.rego --input valid.json 'data.storage_review.allow'
opa eval --format=pretty --data policy.rego --input invalid.json 'data.storage_review.allow'
```

Expected outcomes (not execution logs): strict check succeeds, eight tests pass, valid input returns true, invalid input returns false. An evaluation command successfully returning a false decision is not itself a passing gate: an integration must parse and validate the actual decision. If a test fails, stop and inspect the policy, fixtures and CLI version; don't change the expected outcome merely to get a pass.

## Design decisions

1. Default false, requiring all conditions to be true. Missing or incorrectly typed values cannot satisfy the rule.
2. Use an explicit boolean check to avoid accepting the string "true". The test matrix includes malformed and incomplete records.
3. Keep the prototype independent of provider schema and infrastructure. In practice, use a tested adapter for the source format and document semantics.
4. Require independent review of policy changes and test changes. An exception belongs to an accountable workflow with scope, expiry, compensating measures and evidence, not a hidden override.

| Scenario | Expected decision | Rationale |
|---|---|---|
| Valid production storage | true | Within scope, encrypted, named owner |
| Encryption false | false | Requirement not met |
| Encryption missing | false | Missing evidence |
| Encryption string | false | Wrong type |
| Blank owner | false | Accountability missing |
| Numeric owner | false | Wrong type |
| Nonproduction | false | Outside this demonstration gate |
| Different resource type | false | Outside this demonstration gate |

## Workplace deliverable

Use [review-record.md](review-record.md) to document scope, policy revision, results, enforcement ownership and exception disposition. Test the decision integration independently: verify error handling, actual block behavior, and mapping from configuration input to deployed state. For production, also assess version distribution, access control, availability, audit retention, privacy, and recovery. A local unit-test pass does not establish compliance or effective enforcement in production.

Part 3 will examine delivery-system guardrails and integration choices. Part 4 addresses continuous evidence and exceptions.

## References and validation scope

- [Open Policy Agent documentation](https://www.openpolicyagent.org/docs)
- [Rego policy language](https://www.openpolicyagent.org/docs/policy-language)
- [OPA policy testing](https://www.openpolicyagent.org/docs/policy-testing)
- [OPA management architecture](https://www.openpolicyagent.org/docs/management-introduction)

Original instructional examples and original sequence artwork. No copied vendor logos or third-party graphical assets. All data is synthetic. JSON fixtures were parsed; SVG and PNG were locally checked and the visual inspected at full and mobile-feed sizes. OPA CLI was not available in the preparation environment, so Rego compilation, tests, decision execution and production behavior are not independently demonstrated. No cloud deployment or costs were incurred.
