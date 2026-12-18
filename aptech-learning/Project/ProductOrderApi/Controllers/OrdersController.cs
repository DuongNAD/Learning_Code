using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using ProductOrderApi.Data;
using ProductOrderApi.Models;

namespace ProductOrderApi.Controllers;

[ApiController]
[Route("api/[controller]")]
public class OrdersController : ControllerBase
{
    private readonly AppDbContext _db;

    public OrdersController(AppDbContext db) => _db = db;

    // GET /api/orders
    [HttpGet]
    public async Task<ActionResult<IEnumerable<Order>>> GetAll()
        => await _db.Orders.AsNoTracking().Include(o => o.Product).ToListAsync();

    // GET /api/orders/{id}
    [HttpGet("{id:int}")]
    public async Task<ActionResult<Order>> GetById(int id)
    {
        var order = await _db.Orders.AsNoTracking()
            .Include(o => o.Product)
            .FirstOrDefaultAsync(o => o.Id == id);
        return order is null ? NotFound() : order;
    }

    // POST /api/orders
    [HttpPost]
    public async Task<ActionResult<Order>> Create(Order order)
    {
        if (!await _db.Products.AnyAsync(p => p.Id == order.ProductId))
            return BadRequest($"Sản phẩm có Id = {order.ProductId} không tồn tại.");

        order.Id = 0;
        order.Product = null;
        if (order.OrderDate == default) order.OrderDate = DateTime.UtcNow;

        _db.Orders.Add(order);
        await _db.SaveChangesAsync();

        await _db.Entry(order).Reference(o => o.Product).LoadAsync();
        return CreatedAtAction(nameof(GetById), new { id = order.Id }, order);
    }
}
