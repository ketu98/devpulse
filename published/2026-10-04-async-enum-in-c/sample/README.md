# async-enum-in-c

IAsyncEnumerable<T> allows incremental asynchronous consumption with await foreach. The sample yields five integers and verifies cancellation using WithCancellation and EnumeratorCancellation. This is a streaming sequence demonstration, not a file benchmark; consumers must still implement cancellation, disposal and appropriate backpressure.

## Run

From this folder with the required SDK and dependencies:

```bash
dotnet run --project Sample.csproj
```

The program asserts the expected behavior and exits nonzero on failure.
