# ASP.NET Core rate limiting

With .NET 10 run `dotnet run --project Sample.csproj --urls http://localhost:5000`. Call /api/echo eleven times rapidly from the same IP: the first ten requests should return 200 and the eleventh 429. /health is not rate limited. This policy is local to one process. Do not trust spoofable headers as client identity; configure trusted proxy forwarding where needed.
