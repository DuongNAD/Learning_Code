# ProductOrderApi

ASP.NET Core Web API (.NET 8) quản lý danh sách sản phẩm và đơn hàng.

## Chạy

```
dotnet restore
dotnet run
```

Mở http://localhost:5080/swagger để thử các endpoint.

## Endpoint

| Method | URL | Mô tả |
|---|---|---|
| GET | /api/products | Danh sách sản phẩm |
| GET | /api/products/{id} | Chi tiết sản phẩm |
| POST | /api/products | Thêm sản phẩm |
| PUT | /api/products/{id} | Cập nhật sản phẩm |
| DELETE | /api/products/{id} | Xoá sản phẩm (409 nếu đã có đơn hàng) |
| GET | /api/orders | Danh sách đơn hàng |
| GET | /api/orders/{id} | Chi tiết đơn hàng |
| POST | /api/orders | Thêm đơn hàng (400 nếu ProductId không tồn tại) |

## Ví dụ

```
POST /api/products
{ "name": "Laptop Dell", "price": 15000000, "description": "i5 16GB", "quantity": 10 }

POST /api/orders
{ "customerId": 1, "productId": 1, "quantity": 2 }
```

## Ghi chú

- Validation theo đề: Name 5-255 ký tự, Price >= 0, Quantity sản phẩm >= 0, Quantity đơn hàng >= 1.
- `CustomerId` chỉ là số nguyên (đề không yêu cầu bảng Customer).
- Dùng EF Core InMemory nên dữ liệu mất khi tắt app; đổi sang SQL Server ở `Program.cs`.
