# Example control-to-policy mapping

**Illustrative only.** This local requirement is invented for teaching; it is not mapped to any specific regulatory control.

| Field | Example disposition |
|---|---|
| Requirement | New production object-storage configurations explicitly enable encryption and identify an accountable owner. |
| Control owner | Hypothetical security governance team |
| Implementation owner | Hypothetical platform engineering team |
| Input schema | environment: string; resource_type: string; encrypted: boolean; owner: string |
| In scope | environment == production and resource_type == object-storage |
| Allow | In scope, encrypted is exactly true and owner is a nonempty trimmed string |
| Deny | In scope and either required condition fails; malformed or absent required fields deny |
| Not applicable | Valid scope fields and resource is outside this rule's scope; other rules may apply |
| Invalid input | Malformed or missing scope fields; route for review and do not approve |
| Enforcement | Prevent in-scope deployment when denied or evaluation cannot be verified |
| Evidence | Decision, reasons, rule version, approved input reference, enforcement outcome |
| Exception authority | Documented risk owner, justification, narrow scope, expiration, reviewer and retest |
| Retest | Re-evaluate corrected configuration; separately verify actual deployed state |

Use this mapping as a design review artifact before implementing policy. A decision engine only provides an outcome to the consumer. An enforcement component must implement the approved behavior, and runtime verification remains necessary.
