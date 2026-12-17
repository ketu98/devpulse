# async-enum-in-c

IAsyncEnumerable<T> allows incremental asynchronous consumption with await foreach. The sample yields five integers and verifies cancellation using WithCancellation and EnumeratorCancellation. This is a streaming sequence demonstration, not a file benchmark; consumers must still implement cancellation, disposal and appropriate backpressure.

See the [complete sample and instructions](sample/). Unsupported experimental claims in the original article have been removed.
