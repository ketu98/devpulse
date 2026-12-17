using var cts = new CancellationTokenSource();
var started = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);
var running = WorkAsync(cts.Token, started);
await started.Task;
cts.Cancel();
try
{
    await running;
    throw new InvalidOperationException("Cancellation was not observed.");
}
catch (OperationCanceledException) when (cts.IsCancellationRequested)
{
    Console.WriteLine("PASS: operation observed cancellation.");
}

static async Task WorkAsync(CancellationToken token, TaskCompletionSource started)
{
    token.ThrowIfCancellationRequested();
    started.SetResult();
    await Task.Delay(Timeout.InfiniteTimeSpan, token);
}
