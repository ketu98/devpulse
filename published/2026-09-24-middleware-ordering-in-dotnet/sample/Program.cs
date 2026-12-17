var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();
var trace = new List<string>();
var complete = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);
app.Use(async (ctx,next) => { trace.Add("outer in"); await next(); trace.Add("outer out"); complete.TrySetResult(); });
app.Use(async (ctx,next) => { trace.Add("inner in"); await next(); trace.Add("inner out"); });
app.MapGet("/", () => { trace.Add("endpoint"); return "ok"; });
app.Urls.Add("http://127.0.0.1:0");
await app.StartAsync();
using var http = new HttpClient { BaseAddress = new Uri(app.Urls.Single()) };
try
{
    var response = await http.GetStringAsync("/");
    await complete.Task.WaitAsync(TimeSpan.FromSeconds(5));
    if (response!="ok" ||
        !trace.SequenceEqual(new[]{"outer in","inner in","endpoint","inner out","outer out"}))
        throw new Exception("Order mismatch");
    Console.WriteLine("PASS: middleware onion ordering");
}
finally { await app.StopAsync(); }
