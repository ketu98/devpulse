Understanding Dependency Injection Lifetimes in .NET

Built-in .NET dependency injection creates one singleton per root provider, one scoped instance per scope and a new transient per resolution. This sample tests identity across two explicit scopes. Do not directly inject a scoped service into a singleton; scope validation helps catch captive dependencies. Transient services are not necessarily cheaper, and singleton services must be thread-safe when shared.

💻 Small POC

See the complete implementation and run instructions below.

✅ Key takeaway

Validate behavior using reproducible examples. Do not interpret illustrative output or mock results as production measurements.

🔗 Full POC

https://github.com/ketu98/devpulse/tree/main/published/2026-10-12-dependency-injection-lifetimes/sample

🏷️ #SoftwareEngineering #BackendEngineering #DotNet
