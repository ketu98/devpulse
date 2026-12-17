using System.Collections.Concurrent;

var service = new IdempotencyService();
var calls = 0;
var release = new TaskCompletionSource<bool>(TaskCreationOptions.RunContinuationsAsynchronously);
Task<bool> Work()
{
    Interlocked.Increment(ref calls);
    return release.Task;
}
var first = service.ProcessAsync("order-1", Work);
var second = service.ProcessAsync("order-1", Work);
release.SetResult(true);
if (!(await first && await second) || calls != 1)
    throw new Exception("Duplicate operation executed");
if (!await service.ProcessAsync("order-1", Work) || calls != 1)
    throw new Exception("Completed result was not replayed");
if (await service.ProcessAsync("retry", () => Task.FromResult(false)))
    throw new Exception("Failed operation reported success");
if (!await service.ProcessAsync("retry", () => Task.FromResult(true)))
    throw new Exception("Failed key could not be retried");
Console.WriteLine("PASS: duplicate coalesced, success replayed, failed key retried.");

public sealed class IdempotencyService
{
    private readonly ConcurrentDictionary<string, Lazy<Task<bool>>> entries = new();

    public async Task<bool> ProcessAsync(string key, Func<Task<bool>> operation)
    {
        var entry = entries.GetOrAdd(key, _ => new Lazy<Task<bool>>(operation,
            LazyThreadSafetyMode.ExecutionAndPublication));
        try
        {
            var result = await entry.Value;
            if (!result) RemoveFailed(key, entry);
            return result;
        }
        catch
        {
            RemoveFailed(key, entry);
            throw;
        }
    }

    private void RemoveFailed(string key, Lazy<Task<bool>> entry) =>
        entries.TryRemove(new KeyValuePair<string, Lazy<Task<bool>>>(key, entry));
}
