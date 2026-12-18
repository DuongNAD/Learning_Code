import { useCallback, useEffect, useState } from 'react';
import { api } from './api';
import ProductForm from './components/ProductForm';
import ProductList from './components/ProductList';
import OrderList from './components/OrderList';

export default function App() {
  const [tab, setTab] = useState('products');
  const [products, setProducts] = useState([]);
  const [orders, setOrders] = useState([]);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const load = useCallback(async () => {
    setLoading(true);
    setError('');
    try {
      const [p, o] = await Promise.all([api.getProducts(), api.getOrders()]);
      setProducts(p);
      setOrders(o);
    } catch (e) {
      setError(`Không tải được dữ liệu: ${e.message}. Hãy chắc chắn API đang chạy ở cổng 5080.`);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    load();
  }, [load]);

  const addProduct = async (data) => {
    await api.createProduct(data);
    await load();
  };

  return (
    <div className="container">
      <h1>Quản lý sản phẩm và đơn hàng</h1>

      <nav className="tabs">
        <button className={tab === 'products' ? 'active' : ''} onClick={() => setTab('products')}>
          Sản phẩm ({products.length})
        </button>
        <button className={tab === 'orders' ? 'active' : ''} onClick={() => setTab('orders')}>
          Đơn hàng ({orders.length})
        </button>
        <button className="refresh" onClick={load} disabled={loading}>
          {loading ? 'Đang tải...' : 'Tải lại'}
        </button>
      </nav>

      {error && <p className="error">{error}</p>}

      {tab === 'products' ? (
        <>
          <ProductForm onSubmit={addProduct} />
          <ProductList products={products} />
        </>
      ) : (
        <OrderList orders={orders} />
      )}
    </div>
  );
}
