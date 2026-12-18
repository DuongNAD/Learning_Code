using Microsoft.EntityFrameworkCore;
using ProductOrderApi.Data;

var builder = WebApplication.CreateBuilder(args);

// Database trong bộ nhớ: chạy ngay không cần cài SQL Server.
// Muốn dùng SQL Server: thay bằng options.UseSqlServer(connectionString).
builder.Services.AddDbContext<AppDbContext>(options =>
    options.UseInMemoryDatabase("ProductOrderDb"));

builder.Services.AddControllers();
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen();

var app = builder.Build();

app.UseSwagger();
app.UseSwaggerUI();

app.MapControllers();

app.Run();
