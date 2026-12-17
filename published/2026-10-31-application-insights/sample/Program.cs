using Microsoft.ApplicationInsights;
using Microsoft.ApplicationInsights.Channel;
using Microsoft.ApplicationInsights.DataContracts;
using Microsoft.ApplicationInsights.Extensibility;

using var channel = new CaptureChannel();
using var config = TelemetryConfiguration.CreateDefault();
config.TelemetryChannel = channel;
config.ConnectionString = "InstrumentationKey=00000000-0000-0000-0000-000000000001";
var client = new TelemetryClient(config);
client.TrackRequest(new RequestTelemetry { Name = "HealthCheck", Duration = TimeSpan.FromMilliseconds(120), ResponseCode = "200", Success = true });
client.TrackEvent("HealthCheckCompleted");
client.Flush();
if (!channel.Items.OfType<RequestTelemetry>().Any(x => x.Name=="HealthCheck" && x.Success==true) ||
    !channel.Items.OfType<EventTelemetry>().Any(x => x.Name=="HealthCheckCompleted"))
    throw new Exception("Telemetry not captured");
Console.WriteLine("PASS: request and event captured without network.");

sealed class CaptureChannel : ITelemetryChannel
{
    public List<ITelemetry> Items { get; } = new();
    public bool? DeveloperMode { get; set; }
    public string EndpointAddress { get; set; } = "";
    public void Send(ITelemetry item) => Items.Add(item);
    public void Flush() {}
    public void Dispose() {}
}
