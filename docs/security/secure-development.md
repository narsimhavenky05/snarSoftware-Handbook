# Secure development and privacy

## Threat model
Identify assets, actors, entry points, boundaries and trust assumptions. Model abuse cases and choose mitigations with tests. Review OWASP ASVS and relevant platform guidance; this is a defensive checklist, not a certification.
## Controls
- Authentication establishes identity; authorization checks action AND resource. Deny by default.
- Parametrize database statements; use safe escaping by output context; avoid dynamic code execution.
- Use established password hashing libraries; secure session cookies (HttpOnly, Secure, appropriate SameSite); CSRF protection where cookie auth applies.
- Secrets in dedicated secret stores; rotate exposed keys and scrub logs. Apply least privilege.
- Validate inputs, file types/size and outbound requests; limit resource consumption; set timeouts and quotas.
- Protect dependencies: lockfiles, update policy, scanning, provenance and review. Do not run untrusted workflow code with elevated tokens.
- Collect only needed data; define retention/deletion; encrypt transport and appropriate data at rest; avoid logging private payloads.
## Verification
Unit test authorization decisions; integration test denied cross-tenant access; check headers and cookies; test upload rejection; review logs for secret exposure. Use only authorized labs and environments.
## Incident
Triage evidence, involve owner, contain with approval, preserve logs, rotate affected credentials, recover, notify through approved process, learn.
