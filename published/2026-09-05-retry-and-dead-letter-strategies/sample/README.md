# Retry and Dead Letter Strategies in Azure

Azure Service Bus retry/redelivery and dead-lettering are different from copying errors to blob storage. This cloud sample abandons a test message to permit redelivery, verifies delivery count increases, then dead-letters it with an explicit permanent failure reason and reads/completes it in the DLQ. Run only in an isolated dedicated empty non-session queue and empty DLQ with MaxDeliveryCount at least 3. Use scoped send/listen credentials in environment variables. For production, distinguish transient errors, bounded retries, broker dead-letter rules and idempotency; don't treat an ambiguous operation failure as safe to retry.

## Run

From this folder with the required SDK and dependencies:

```bash
dotnet run --project Sample.csproj
```

This cloud integration requires actual configured infrastructure. Building it is not evidence that the cloud behavior has been tested.
