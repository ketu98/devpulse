# Understanding Dependency Injection Lifetimes in .NET

Built-in .NET dependency injection creates one singleton per root provider, one scoped instance per scope and a new transient per resolution. This sample tests identity across two explicit scopes. Do not directly inject a scoped service into a singleton; scope validation helps catch captive dependencies. Transient services are not necessarily cheaper, and singleton services must be thread-safe when shared.

## Run

From this folder with the required SDK and dependencies:

```bash
dotnet run --project Sample.csproj
```

The program asserts the expected behavior and exits nonzero on failure.
