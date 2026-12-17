# Mastering Output Caching in ASP.NET Core Applications

Server-side ASP.NET Core output caching uses AddOutputCache, UseOutputCache and endpoint policies such as CacheOutput. It differs from ResponseCache, which controls HTTP caching headers. This app verifies that a cached endpoint executes once while an uncached endpoint executes twice. Personalized/authenticated responses need careful cache policies and keys; don't cache them indiscriminately.

## Run

From this folder with the required SDK and dependencies:

```bash
dotnet run --project Sample.csproj
```

The program asserts the expected behavior and exits nonzero on failure.
