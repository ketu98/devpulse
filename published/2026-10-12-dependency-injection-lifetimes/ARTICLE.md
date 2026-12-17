# Understanding Dependency Injection Lifetimes in .NET

Built-in .NET dependency injection creates one singleton per root provider, one scoped instance per scope and a new transient per resolution. This sample tests identity across two explicit scopes. Do not directly inject a scoped service into a singleton; scope validation helps catch captive dependencies. Transient services are not necessarily cheaper, and singleton services must be thread-safe when shared.

See the [complete sample and instructions](sample/). Unsupported experimental claims in the original article have been removed.
