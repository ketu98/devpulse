using Azure.Messaging.ServiceBus;

var connection = Environment.GetEnvironmentVariable("SERVICE_BUS_CONNECTION") ?? throw new InvalidOperationException("Set SERVICE_BUS_CONNECTION");
var queue = Environment.GetEnvironmentVariable("SERVICE_BUS_TEST_QUEUE") ?? throw new InvalidOperationException("Set a dedicated empty SERVICE_BUS_TEST_QUEUE");
await using var client = new ServiceBusClient(connection);
await using var sender = client.CreateSender(queue);
await using var receiver = client.CreateReceiver(queue);
var id=Guid.NewGuid().ToString();
await sender.SendMessageAsync(new ServiceBusMessage("demo") { MessageId=id });
var message=await receiver.ReceiveMessageAsync(TimeSpan.FromSeconds(20)) ?? throw new Exception("No message received");
if (message.MessageId!=id || message.Body.ToString()!="demo")
{
    await receiver.AbandonMessageAsync(message);
    throw new Exception("Unexpected message; use an isolated empty queue");
}
await receiver.CompleteMessageAsync(message);
Console.WriteLine("PASS: sent, received and completed test message");
