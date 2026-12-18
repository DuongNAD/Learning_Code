import { useState } from 'react';

const empty = { name: '', price: '', description: '', quantity: '' };

export default function ProductForm({ onSubmit }) {
  const [form, setForm] = useState(empty);
  const [error, setError] = useState('');
  const [saving, setSaving] = useState(false);

  const change = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const submit = async (e) => {
    e.preventDefault();
    setError('');

    const name = form.name.trim();
    const price = Number(form.price);
    const quantity = Number(form.quantity);

    if (name.length < 5 || name.length > 255) return setError('Tên sản phẩm phải từ 5 đến 255 ký tự.');
    if (form.price === '' || Number.isNaN(price) || price < 0) return setError('Giá phải là số từ 0 trở lên.');
    if (form.quantity === '' || !Number.isInteger(quantity) || quantity < 0)
      return setError('Số lượng phải là số nguyên từ 0 trở lên.');

    setSaving(true);
    try {
      await onSubmit({ name, price, description: form.description.trim() || null, quantity });
      setForm(empty);
    } catch (err) {
      setError(err.message);
    } finally {
      setSaving(false);
    }
  };

  return (
    <form className="card form" onSubmit={submit}>
      <h2>Thêm sản phẩm</h2>
      <label>
        Tên sản phẩm
        <input name="name" value={form.name} onChange={change} placeholder="Ít nhất 5 ký tự" />
      </label>
      <div className="row">
        <label>
          Giá
          <input name="price" type="number" min="0" step="any" value={form.price} onChange={change} />
        </label>
        <label>
          Số lượng
          <input name="quantity" type="number" min="0" step="1" value={form.quantity} onChange={change} />
        </label>
      </div>
      <label>
        Mô tả
        <textarea name="description" rows="2" value={form.description} onChange={change} />
      </label>
      {error && <p className="error">{error}</p>}
      <button type="submit" disabled={saving}>{saving ? 'Đang lưu...' : 'Thêm sản phẩm'}</button>
    </form>
  );
}
