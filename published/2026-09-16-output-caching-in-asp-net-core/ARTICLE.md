# Mastering Output Caching in ASP.NET Core Applications

Server-side ASP.NET Core output caching uses AddOutputCache, UseOutputCache and endpoint policies such as CacheOutput. It differs from ResponseCache, which controls HTTP caching headers. This app verifies that a cached endpoint executes once while an uncached endpoint executes twice. Personalized/authenticated responses need careful cache policies and keys; don't cache them indiscriminately.

See the [complete sample and instructions](sample/). Unsupported experimental claims in the original article have been removed.
