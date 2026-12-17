using System.Net;
using Microsoft.Extensions.DependencyInjection;

var services = new ServiceCollection();
var handlers = 0;
services.AddHttpClient("demo").ConfigurePrimaryHttpMessageHandler(() =>
{
    Interlocked.Increment(ref handlers);
    return new MockHandler();
});
using var provider = services.BuildServiceProvider();
var factory = provider.GetRequiredService<IHttpClientFactory>();
using (var a = factory.CreateClient("demo"))
using (var b = factory.CreateClient("demo"))
{
    using var one = await a.GetAsync("https://example.invalid/");
    using var two = await b.GetAsync("https://example.invalid/");
    if (!one.IsSuccessStatusCode || !two.IsSuccessStatusCode || handlers != 1)
        throw new Exception("Handler reuse failed");
}
Console.WriteLine("PASS: two clients reused a pooled primary handler.");

sealed class MockHandler : HttpMessageHandler
{
    protected override Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken token)
        => Task.FromResult(new HttpResponseMessage(HttpStatusCode.OK));
}
