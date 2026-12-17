using Microsoft.AspNetCore.Diagnostics.HealthChecks;
using Microsoft.Extensions.Diagnostics.HealthChecks;

var ready = true;
var builder = WebApplication.CreateBuilder(args);
builder.Services.AddHealthChecks().AddCheck("dependency", () => ready ? HealthCheckResult.Healthy() : HealthCheckResult.Unhealthy(), tags: ["ready"]);
var app=builder.Build();
app.MapHealthChecks("/live", new HealthCheckOptions { Predicate = _ => false });
app.MapHealthChecks("/ready", new HealthCheckOptions { Predicate = c => c.Tags.Contains("ready") });
app.Urls.Add("http://127.0.0.1:0");
await app.StartAsync();
using var http = new HttpClient { BaseAddress = new Uri(app.Urls.Single()) };
try
{
    using var first = await http.GetAsync("/ready");
    ready=false;
    using var second = await http.GetAsync("/ready");
    using var live = await http.GetAsync("/live");
    if ((int)first.StatusCode!=200 || (int)second.StatusCode!=503 || (int)live.StatusCode!=200)
        throw new Exception("Health check behavior incorrect");
    Console.WriteLine("PASS: readiness failure does not fail liveness");
}
finally { await app.StopAsync(); }
