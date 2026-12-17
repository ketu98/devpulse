# Implementing a Background Service in ASP.NET Core

BackgroundService integrates long-running work with the .NET generic host lifecycle, also used by ASP.NET Core. This test checks startup and cooperative cancellation at host shutdown. Background services are singleton registrations; create scopes when using scoped services. Add bounded work, error handling and durable job processing as the workload requires.

## Run

From this folder with the required SDK and dependencies:

```bash
dotnet run --project Sample.csproj
```

The program asserts the expected behavior and exits nonzero on failure.
