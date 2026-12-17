# Understanding HttpClientFactory and Socket Exhaustion in .NET

Creating and disposing an HTTP client with a new connection pool for every request can waste sockets. IHttpClientFactory manages primary handler lifetimes while producing short-lived client wrappers. This offline POC proves two clients of the same name share a mock primary handler; it does not measure sockets, network performance or DNS refresh. Long-lived HttpClient with a suitably configured SocketsHttpHandler is another supported strategy.

See the [complete sample and instructions](sample/). Unsupported experimental claims in the original article have been removed.
