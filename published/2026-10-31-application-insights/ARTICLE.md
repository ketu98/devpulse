# Monitor and Analyze Azure Application Performance with Application Insights

Application Insights supports telemetry about requests, events, exceptions and dependencies. This SDK POC uses a local capture channel and a dummy identifier, so telemetry cannot leave the process. Assertions inspect recorded request and event data. It does not prove Azure ingestion or dashboards. For deployment use an approved connection string and assess sampling, personal data, retention and Azure Monitor OpenTelemetry options.

See the [complete sample and instructions](sample/). Unsupported experimental claims in the original article have been removed.
