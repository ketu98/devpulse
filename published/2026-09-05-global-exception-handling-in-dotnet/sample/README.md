# Global Exception Handling in .NET with Custom Filters and Resilience

Global exception-handler middleware catches unhandled downstream exceptions and produces standardized ProblemDetails responses when possible. This sample verifies a 500 response with no private exception message and a subsequent successful request. MVC exception filters work within MVC and do not catch every middleware exception. Log diagnostics internally and avoid leaking implementation details.

## Run

From this folder with the required SDK and dependencies:

```bash
dotnet run --project Sample.csproj
```

The program asserts the expected behavior and exits nonzero on failure.
