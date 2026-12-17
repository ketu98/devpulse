using Microsoft.AspNetCore.Mvc;

var builder = WebApplication.CreateBuilder(args);
builder.Services.AddControllers();
var app = builder.Build();
app.MapGet("/minimal/hello", () => "Hello from Minimal API");
app.MapControllers();
app.Run();

[ApiController]
[Route("values")]
public sealed class ValuesController : ControllerBase
{
    [HttpGet("world")]
    public IActionResult GetWorld() => Ok("Hello from Controller");
}
