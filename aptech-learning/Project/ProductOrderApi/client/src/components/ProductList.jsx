const money = new Intl.NumberFormat('vi-VN');

export default function ProductList({ products }) {
  return (
    <div className="card">
      <h2>Danh sách sản phẩm</h2>
      {products.length === 0 ? (
        <p className="muted">Chưa có sản phẩm nào.</p>
      ) : (
        <table>
          <thead>
            <tr><th>ID</th><th>Tên</th><th>Giá</th><th>Số lượng</th><th>Mô tả</th></tr>
          </thead>
          <tbody>
            {products.map((p) => (
              <tr key={p.id}>
                <td>{p.id}</td>
                <td>{p.name}</td>
                <td>{money.format(p.price)}</td>
                <td>{p.quantity}</td>
                <td>{p.description}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}
