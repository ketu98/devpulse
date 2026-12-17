using Polly;
using Polly.Retry;
using Polly.CircuitBreaker;

var retries = 0;
var retry = new ResiliencePipelineBuilder().AddRetry(new RetryStrategyOptions {
    ShouldHandle = new PredicateBuilder().Handle<InvalidOperationException>(),
    MaxRetryAttempts = 2, Delay = TimeSpan.Zero
}).Build();
retry.Execute(() => { if (++retries < 3) throw new InvalidOperationException("transient"); });
if (retries != 3) throw new Exception("Retry behavior wrong");

var breaker = new ResiliencePipelineBuilder().AddCircuitBreaker(new CircuitBreakerStrategyOptions {
    ShouldHandle = new PredicateBuilder().Handle<InvalidOperationException>(),
    FailureRatio = 1, MinimumThroughput = 2,
    SamplingDuration = TimeSpan.FromSeconds(30), BreakDuration = TimeSpan.FromSeconds(30)
}).Build();
var calls = 0;
for (int i = 0; i < 2; i++)
{
    try { breaker.Execute(() => { calls++; throw new InvalidOperationException("failure"); }); }
    catch (InvalidOperationException) { }
}
try
{
    breaker.Execute(() => { calls++; });
    throw new Exception("Circuit did not open");
}
catch (BrokenCircuitException) { }
if (calls != 2) throw new Exception("Open breaker did not short-circuit");
Console.WriteLine("PASS: bounded retry and open circuit");
