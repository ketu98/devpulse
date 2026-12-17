using Microsoft.Extensions.DependencyInjection;

var services = new ServiceCollection();
services.AddSingleton<Singleton>();
services.AddScoped<Scoped>();
services.AddTransient<Transient>();
using var provider = services.BuildServiceProvider(new ServiceProviderOptions { ValidateScopes = true });
using var a = provider.CreateScope();
using var b = provider.CreateScope();
var x = a.ServiceProvider; var y = b.ServiceProvider;
if (!ReferenceEquals(x.GetRequiredService<Singleton>(),y.GetRequiredService<Singleton>()) ||
    !ReferenceEquals(x.GetRequiredService<Scoped>(),x.GetRequiredService<Scoped>()) ||
    ReferenceEquals(x.GetRequiredService<Scoped>(),y.GetRequiredService<Scoped>()) ||
    ReferenceEquals(x.GetRequiredService<Transient>(),x.GetRequiredService<Transient>()))
    throw new Exception("Lifetime assertion failed");
Console.WriteLine("PASS: singleton, scoped and transient lifetimes");
class Singleton {}
class Scoped {}
class Transient {}
