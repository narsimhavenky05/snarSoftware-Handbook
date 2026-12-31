# AI / LLM Engineer

Category: Data & AI

## Responsibility
Build useful AI applications with evaluation, safe tool use and grounded outputs.

## Roadmap: foundation to advanced

- Foundation: Python/TS; APIs; embeddings; tokens; retrieval; prompt design.
- Intermediate: RAG; chunking; structured outputs; tool schemas; eval datasets; data permissions.
- Advanced: Prompt-injection mitigation; grounding checks; latency/cost controls; model routing; red teaming and human review.

## Tools and technologies
Vector search, model SDKs, evaluation harnesses, PostgreSQL. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Define task and eval rubric → choose baseline → build retrieval with ACL → generate structured output → evaluate and test injection → monitor costs and quality.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Build a technical-doc assistant with citations, access control, answer abstention, evaluation and no unrestricted tool execution.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Explain retrieval recall vs precision, hallucinations, prompt injection, PII and evaluation design.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
