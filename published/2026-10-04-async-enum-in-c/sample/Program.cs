using System.Runtime.CompilerServices;

static async IAsyncEnumerable<int> Generate([EnumeratorCancellation] CancellationToken token = default)
{
    for (var i=0;i<5;i++)
    {
        token.ThrowIfCancellationRequested();
        await Task.Yield();
        yield return i;
    }
}
var values = new List<int>();
await foreach(var n in Generate()) values.Add(n);
if (!values.SequenceEqual(Enumerable.Range(0,5))) throw new Exception("Wrong sequence");
using var cts = new CancellationTokenSource();
try
{
    await foreach(var n in Generate().WithCancellation(cts.Token)) cts.Cancel();
    throw new Exception("Cancellation ignored");
}
catch (OperationCanceledException) when (cts.IsCancellationRequested) {}
Console.WriteLine("PASS: async iteration and cancellation");
