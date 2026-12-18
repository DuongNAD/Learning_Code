const money = new Intl.NumberFormat('vi-VN');

export default function OrderList({ orders }) {
  return (
    <div className="card">
      <h2>Danh sách đơn hàng</h2>
      {orders.length === 0 ? (
        <p className="muted">Chưa có đơn hàng nào.</p>
      ) : (
        <table>
          <thead>
            <tr>
              <th>ID</th><th>Ngày đặt</th><th>Khách hàng</th><th>Sản phẩm</th><th>Số lượng</th><th>Thành tiền</th>
            </tr>
          </thead>
          <tbody>
            {orders.map((o) => (
              <tr key={o.id}>
                <td>{o.id}</td>
                <td>{new Date(o.orderDate).toLocaleString('vi-VN')}</td>
                <td>{o.customerId}</td>
                <td>{o.product ? o.product.name : `#${o.productId}`}</td>
                <td>{o.quantity}</td>
                <td>{o.product ? money.format(o.product.price * o.quantity) : '-'}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}
