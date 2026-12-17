using Azure.Messaging.ServiceBus;

var connection=Environment.GetEnvironmentVariable("SERVICE_BUS_CONNECTION") ?? throw new InvalidOperationException("Set SERVICE_BUS_CONNECTION");
var queue=Environment.GetEnvironmentVariable("SERVICE_BUS_TEST_QUEUE") ?? throw new InvalidOperationException("Set dedicated empty SERVICE_BUS_TEST_QUEUE");
await using var client=new ServiceBusClient(connection);
await using var sender=client.CreateSender(queue);
await using var receiver=client.CreateReceiver(queue);
await using var dead=client.CreateReceiver(queue,new ServiceBusReceiverOptions { SubQueue=SubQueue.DeadLetter });
var id=Guid.NewGuid().ToString();
await sender.SendMessageAsync(new ServiceBusMessage("invalid-payload"){ MessageId=id });
async Task<ServiceBusReceivedMessage> ReceiveOwn(ServiceBusReceiver r)
{
    var m=await r.ReceiveMessageAsync(TimeSpan.FromSeconds(30)) ?? throw new Exception("Expected message missing");
    if (m.MessageId!=id) { await r.AbandonMessageAsync(m); throw new Exception("Use an isolated empty queue and DLQ"); }
    return m;
}
var first=await ReceiveOwn(receiver);
await receiver.AbandonMessageAsync(first);
var retry=await ReceiveOwn(receiver);
if (retry.DeliveryCount<=first.DeliveryCount) throw new Exception("Expected redelivery");
await receiver.DeadLetterMessageAsync(retry,"InvalidPayload","Deterministic test failure");
var rejected=await ReceiveOwn(dead);
if (rejected.DeadLetterReason!="InvalidPayload") throw new Exception("Unexpected reason");
await dead.CompleteMessageAsync(rejected);
Console.WriteLine("PASS: abandoned, redelivered and explicitly dead-lettered test message");
