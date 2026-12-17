# CancellationToken

Run `dotnet run --project Sample.csproj` with .NET 10. The harness starts an asynchronous operation, waits for the start signal, cancels, and asserts that cancellation propagates as an OperationCanceledException. This is deterministic, with no manual Ctrl+C required.
