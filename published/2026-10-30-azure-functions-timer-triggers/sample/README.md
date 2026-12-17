# Azure Functions Timer Triggers: Scheduling Workloads with Precision

A timer-triggered isolated Azure Function receives TimerInfo, not an HTTP request, and logs an invocation every ten minutes using a six-field NCRONTAB expression. Default schedule time zone is UTC. Runtime scheduling, restart behavior and past-due execution depend on host/storage configuration; do not assume exact timing or exactly-once effects. Make workloads idempotent. This project targets .NET 8 for the v4 isolated worker runtime. For local execution install Azure Functions Core Tools v4 and Azurite, start Azurite, and copy the example settings to local.settings.json.

## Run

From this folder with the required SDK and dependencies:

```bash
dotnet build Sample.csproj
# After starting Azurite and copying local.settings.example.json to local.settings.json:
func start
```

This cloud integration requires actual configured infrastructure. Building it is not evidence that the cloud behavior has been tested.
