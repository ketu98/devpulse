# DevPulse POC audit

All 39 indexed samples were reviewed in two repair passes. The examples have been revised to match their actual behavior, remove fabricated measurements, and provide run instructions and executable assertions where practical.

## Verification scope

- Eight samples repaired in the first pass: six .NET examples with passing Actions tests; two SQL Server examples included in the backlog SQL job.
- This pass: 15 Python examples, 14 .NET examples, and two SQL Server examples.
- The three cloud integrations (2026-10-30-azure-functions-timer-triggers, 2026-09-08-azure-service-bus-basics, 2026-09-05-retry-and-dead-letter-strategies) are build-only in CI. They require isolated configured cloud/test infrastructure to verify runtime behavior. No Azure services are provisioned and no real credentials are used in CI.
- AI examples explicitly distinguish deterministic mocks or lexical demonstrations from actual LLM/model calls.
- Historical LinkedIn posts were not edited; corrected queue drafts and repository articles are available.

See [backlog workflow runs](https://github.com/ketu98/devpulse/actions/workflows/validate-devpulse-backlog.yml) and [earlier .NET workflow runs](https://github.com/ketu98/devpulse/actions/workflows/validate-repaired-dotnet-pocs.yml) for live results. Only passing runs constitute verification. Generated drafts remain subject to manual review before publishing.
