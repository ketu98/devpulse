# Health Checks in ASP.NET Core: Monitor and Maintain Application Stability

Liveness checks whether the process is alive; readiness checks whether it can accept traffic. This local ASP.NET Core sample simulates a dependency failure and verifies that readiness returns 503 while liveness remains 200. Real checks should use bounded timeouts, avoid exposing details publicly, and avoid excessive downstream load.

## Run

From this folder with the required SDK and dependencies:

```bash
dotnet run --project Sample.csproj
```

The program asserts the expected behavior and exits nonzero on failure.
