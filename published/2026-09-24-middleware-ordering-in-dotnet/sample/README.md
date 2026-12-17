# Understanding Middleware Ordering in ASP.NET Core

Middleware runs in registration order on the incoming request and unwinds in reverse order after downstream completion. A terminal middleware may short-circuit the rest of the pipeline. This self-testing local Kestrel app checks the exact order around an endpoint. Place error handling early and authentication before authorization when relevant.

## Run

From this folder with the required SDK and dependencies:

```bash
dotnet run --project Sample.csproj
```

The program asserts the expected behavior and exits nonzero on failure.
