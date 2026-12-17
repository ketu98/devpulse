var builder=WebApplication.CreateBuilder(args);
builder.Services.AddProblemDetails();
var app=builder.Build();
app.UseExceptionHandler();
app.MapGet("/fail", IResult () => throw new InvalidOperationException("private diagnostic"));
app.MapGet("/ok", () => "ok");
app.Urls.Add("http://127.0.0.1:0");
await app.StartAsync();
using var http = new HttpClient { BaseAddress = new Uri(app.Urls.Single()) };
try
{
    using var failure=await http.GetAsync("/fail");
    var body=await failure.Content.ReadAsStringAsync();
    if ((int)failure.StatusCode!=500 || failure.Content.Headers.ContentType?.MediaType!="application/problem+json" ||
        body.Contains("private diagnostic") || await http.GetStringAsync("/ok")!="ok")
        throw new Exception("Exception response mismatch");
    Console.WriteLine("PASS: safe problem details and continued service");
}
finally { await app.StopAsync(); }
