using Microsoft.Azure.Functions.Worker;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;

new HostBuilder().ConfigureFunctionsWorkerDefaults().Build().Run();

public class TimerJob(ILogger<TimerJob> logger)
{
    [Function("TimerJob")]
    public void Run([TimerTrigger("0 */10 * * * *")] TimerInfo timer)
        => logger.LogInformation("Timer tick {UtcNow}; past due {PastDue}", DateTimeOffset.UtcNow, timer.IsPastDue);
}
