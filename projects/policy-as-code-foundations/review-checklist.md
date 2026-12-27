# Policy-as-code review checklist

- [ ] Written requirement, owner, authoritative source, scope and review date identified.
- [ ] Input contract identifies required types, missing values and unknown scope.
- [ ] Allow, deny, not-applicable and evaluation-error behavior defined separately.
- [ ] Positive, negative, missing-field and malformed-input cases defined.
- [ ] Policy code changes have versioning and an authorized reviewer.
- [ ] Enforcement point is separate from evaluation and has documented fallback.
- [ ] Enforcement and evaluation results are distinguishable in evidence.
- [ ] Evidence stores approved fields or protected references; no secrets or unnecessary regulated data.
- [ ] Exceptions have accountable approval, scope, reason, expiry and re-evaluation.
- [ ] Runtime configuration drift and the actual behavior of the deployed control are evaluated separately.
- [ ] Rollback and response ownership defined; expired exceptions and unresolved findings monitored.

**Review outcome:** Not assessed / Accepted for prototype / Requires remediation.  
**Reviewer:** Synthetic role or authorized reviewer.  
**Follow-up owner and due date:** Document independently.  
**Limitations:** This is an original educational template, not an official compliance form or decision.
