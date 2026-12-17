# Implementing a Background Service in ASP.NET Core

BackgroundService integrates long-running work with the .NET generic host lifecycle, also used by ASP.NET Core. This test checks startup and cooperative cancellation at host shutdown. Background services are singleton registrations; create scopes when using scoped services. Add bounded work, error handling and durable job processing as the workload requires.

See the [complete sample and instructions](sample/). Unsupported experimental claims in the original article have been removed.
