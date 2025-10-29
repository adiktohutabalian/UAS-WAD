import React, { useState, useEffect } from 'react';
import Header from '../components/Header';
import api from '../utils/api';
import { toast } from 'sonner';
import { Save } from 'lucide-react';

const StockAdjustment = () => {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(false);
  const [formData, setFormData] = useState({
    product_id: '',
    quantity: '',
    reason: '',
    warehouse: ''
  });

  useEffect(() => {
    fetchProducts();
  }, []);

  const fetchProducts = async () => {
    try {
      const response = await api.get('/products');
      setProducts(response.data);
    } catch (error) {
      console.error('Failed to fetch products');
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      await api.post('/stock/adjust', {
        ...formData,
        quantity: parseInt(formData.quantity),
        warehouse: formData.warehouse || null
      });
      toast.success('Stock adjusted successfully');
      setFormData({ product_id: '', quantity: '', reason: '', warehouse: '' });
    } catch (error) {
      toast.error('Failed to adjust stock');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex-1 bg-gray-50">
      <Header title="Stock Adjustment" breadcrumbs={['Inventory', 'Stock Adjustment']} />
      
      <div className="p-8">
        <div className="max-w-2xl mx-auto bg-white rounded-xl shadow-sm border border-gray-100 p-8">
          <h3 className="text-lg font-semibold mb-6">Adjust Product Stock</h3>
          
          <form onSubmit={handleSubmit} className="space-y-6">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Product *</label>
              <select
                value={formData.product_id}
                onChange={(e) => setFormData({ ...formData, product_id: e.target.value })}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-[#00A3E0] focus:border-transparent outline-none"
                required
                data-testid="product-select"
              >
                <option value="">Select Product</option>
                {products.map(p => (
                  <option key={p.id} value={p.id}>
                    {p.sku} - {p.name} (Current Stock: {p.stock})
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Quantity *</label>
              <input
                type="number"
                value={formData.quantity}
                onChange={(e) => setFormData({ ...formData, quantity: e.target.value })}
                placeholder="Use negative number to decrease stock"
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-[#00A3E0] focus:border-transparent outline-none"
                required
                data-testid="quantity-input"
              />
              <p className="text-xs text-gray-500 mt-1">Example: +10 to add, -5 to reduce</p>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Reason *</label>
              <select
                value={formData.reason}
                onChange={(e) => setFormData({ ...formData, reason: e.target.value })}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-[#00A3E0] focus:border-transparent outline-none"
                required
                data-testid="reason-select"
              >
                <option value="">Select Reason</option>
                <option value="Damaged">Damaged</option>
                <option value="Lost">Lost</option>
                <option value="Found">Found</option>
                <option value="Return">Return</option>
                <option value="Restock">Restock</option>
                <option value="Others">Others</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Warehouse</label>
              <input
                type="text"
                value={formData.warehouse}
                onChange={(e) => setFormData({ ...formData, warehouse: e.target.value })}
                placeholder="e.g. Main Warehouse"
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-[#00A3E0] focus:border-transparent outline-none"
                data-testid="warehouse-input"
              />
            </div>

            <button
              type="submit"
              disabled={loading}
              className="w-full flex items-center justify-center gap-2 px-6 py-3 bg-[#00A3E0] text-white rounded-lg hover:bg-[#0092c9] transition-colors disabled:opacity-50"
              data-testid="submit-button"
            >
              <Save size={20} />
              {loading ? 'Adjusting...' : 'Adjust Stock'}
            </button>
          </form>
        </div>
      </div>
    </div>
  );
};

export default StockAdjustment;