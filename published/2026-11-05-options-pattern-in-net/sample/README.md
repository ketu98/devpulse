# The Options Pattern in .NET for Clean and Flexible Configuration

The options pattern binds configuration to typed objects exposed through IOptions<T>. Validate values rather than injecting unvalidated strings. This console POC checks valid binding and rejects an invalid port. IOptions is cached, IOptionsSnapshot is scoped, and IOptionsMonitor supports change notifications when the provider supplies them. For startup validation in a hosted application, use ValidateOnStart.

## Run

From this folder with the required SDK and dependencies:

```bash
dotnet run --project Sample.csproj
```

The program asserts the expected behavior and exits nonzero on failure.
