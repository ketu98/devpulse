using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;

var builder = Host.CreateApplicationBuilder();
builder.Services.AddSingleton<Probe>();
builder.Services.AddHostedService<Worker>();
using var app = builder.Build();
await app.StartAsync();
var probe = app.Services.GetRequiredService<Probe>();
await probe.Started.Task.WaitAsync(TimeSpan.FromSeconds(5));
await app.StopAsync().WaitAsync(TimeSpan.FromSeconds(5));
if (!probe.Stopped.Task.IsCompletedSuccessfully) throw new Exception("Worker did not stop");
Console.WriteLine("PASS: worker started and observed host cancellation");

sealed class Probe
{
    public TaskCompletionSource Started { get; } = new(TaskCreationOptions.RunContinuationsAsynchronously);
    public TaskCompletionSource Stopped { get; } = new(TaskCreationOptions.RunContinuationsAsynchronously);
}
sealed class Worker(Probe probe) : BackgroundService
{
    protected override async Task ExecuteAsync(CancellationToken stoppingToken)
    {
        probe.Started.TrySetResult();
        try { await Task.Delay(Timeout.InfiniteTimeSpan, stoppingToken); }
        catch (OperationCanceledException) when (stoppingToken.IsCancellationRequested) { }
        finally { probe.Stopped.TrySetResult(); }
    }
}
