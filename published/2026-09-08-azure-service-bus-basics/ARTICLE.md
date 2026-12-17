# Azure Service Bus Basics Overview

Azure Service Bus queues support asynchronous messaging and PeekLock settlement. The modern Azure.Messaging.ServiceBus SDK sample sends a uniquely identified test message, receives it and completes it. Use a dedicated empty non-session test queue and a least-privilege authorization policy with send/listen rights. Supply credentials only through environment variables; production apps should prefer managed identity where supported. This is a real cloud integration that requires setup, not a simulated broker. At-least-once delivery requires idempotent consumers.

See the [complete sample and instructions](sample/). Unsupported experimental claims in the original article have been removed.
