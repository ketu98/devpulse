var builder = WebApplication.CreateBuilder(args);
builder.Services.AddOutputCache();
var app=builder.Build();
app.UseOutputCache();
var calls=0;
app.MapGet("/cached", () => Interlocked.Increment(ref calls).ToString()).CacheOutput();
app.MapGet("/fresh", () => Interlocked.Increment(ref calls).ToString());
app.Urls.Add("http://127.0.0.1:0");
await app.StartAsync();
using var http = new HttpClient { BaseAddress = new Uri(app.Urls.Single()) };
try
{
    var a=await http.GetStringAsync("/cached");
    var b=await http.GetStringAsync("/cached");
    var c=await http.GetStringAsync("/fresh");
    var d=await http.GetStringAsync("/fresh");
    if (a!=b || c==d || calls!=3) throw new Exception("Output caching mismatch");
    Console.WriteLine("PASS: cached endpoint reused server output; fresh endpoint did not");
}
finally { await app.StopAsync(); }
