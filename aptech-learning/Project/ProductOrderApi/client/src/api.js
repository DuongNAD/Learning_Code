async function request(path, options = {}) {
  const response = await fetch(path, {
    ...options,
    headers: { 'Content-Type': 'application/json', ...(options.headers || {}) }
  });

  if (!response.ok) {
    const text = await response.text();
    throw new Error(readError(text) || `HTTP ${response.status}`);
  }
  if (response.status === 204) return null;
  return response.json();
}

// API trả về chuỗi thường (BadRequest("...")) hoặc ProblemDetails có "errors".
function readError(text) {
  try {
    const data = JSON.parse(text);
    if (data.errors) return Object.values(data.errors).flat().join(' ');
    return data.title || text;
  } catch {
    return text;
  }
}

export const api = {
  getProducts: () => request('/api/products'),
  createProduct: (data) =>
    request('/api/products', { method: 'POST', body: JSON.stringify(data) }),
  getOrders: () => request('/api/orders')
};
