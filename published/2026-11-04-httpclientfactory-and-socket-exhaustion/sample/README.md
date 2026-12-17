# Understanding HttpClientFactory and Socket Exhaustion in .NET

Creating and disposing an HTTP client with a new connection pool for every request can waste sockets. IHttpClientFactory manages primary handler lifetimes while producing short-lived client wrappers. This offline POC proves two clients of the same name share a mock primary handler; it does not measure sockets, network performance or DNS refresh. Long-lived HttpClient with a suitably configured SocketsHttpHandler is another supported strategy.

## Run

From this folder with the required SDK and dependencies:

```bash
dotnet run --project Sample.csproj
```

The program asserts the expected behavior and exits nonzero on failure.
