using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Options;

var config = new ConfigurationBuilder().AddInMemoryCollection(
    new Dictionary<string,string?> { ["Api:Port"] = "8080" }).Build();
var services = new ServiceCollection();
services.AddOptions<ApiOptions>().Bind(config.GetSection("Api"))
    .Validate(o => o.Port is > 0 and <= 65535, "Invalid port");
using var provider = services.BuildServiceProvider();
if (provider.GetRequiredService<IOptions<ApiOptions>>().Value.Port != 8080) throw new Exception("Binding failed");
config["Api:Port"] = "0";
using var invalid = services.BuildServiceProvider();
try { _ = invalid.GetRequiredService<IOptions<ApiOptions>>().Value; }
catch (OptionsValidationException) { Console.WriteLine("PASS: options binding and validation"); return; }
throw new Exception("Invalid config accepted");

public class ApiOptions { public int Port { get; set; } }
