import React, { useState, useEffect } from 'react';
import Header from '../components/Header';
import api from '../utils/api';
import { AlertTriangle, Package, TrendingUp, Warehouse } from 'lucide-react';

const InventoryOverview = () => {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    fetchProducts();
  }, []);

  const fetchProducts = async () => {
    try {
      const response = await api.get('/products');
      setProducts(response.data);
    } catch (error) {
      console.error('Failed to fetch products');
    } finally {
      setLoading(false);
    }
  };

  const filteredProducts = products.filter(p => {
    if (filter === 'low') return p.stock <= p.min_stock && p.stock > 0;
    if (filter === 'out') return p.stock === 0;
    return true;
  });

  const totalValue = products.reduce((sum, p) => sum + (p.price * p.stock), 0);
  const lowStockCount = products.filter(p => p.stock <= p.min_stock && p.stock > 0).length;
  const outOfStockCount = products.filter(p => p.stock === 0).length;

  const StockStatus = ({ stock, minStock }) => {
    if (stock === 0) return <span className="text-red-600 font-medium">Out of Stock</span>;
    if (stock <= minStock) return <span className="text-orange-600 font-medium">Low Stock</span>;
    return <span className="text-green-600 font-medium">In Stock</span>;
  };

  return (
    <div className="flex-1 bg-gray-50">
      <Header title="Stock Overview" breadcrumbs={['Inventory', 'Stock Overview']} />
      
      <div className="p-8">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600 mb-1">Total Products</p>
                <h3 className="text-3xl font-bold text-gray-900">{products.length}</h3>
              </div>
              <div className="p-4 rounded-xl bg-blue-50">
                <Package className="text-blue-500" size={28} />
              </div>
            </div>
          </div>

          <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600 mb-1">Total Stock Value</p>
                <h3 className="text-2xl font-bold text-gray-900">Rp {totalValue.toLocaleString()}</h3>
              </div>
              <div className="p-4 rounded-xl bg-green-50">
                <TrendingUp className="text-green-500" size={28} />
              </div>
            </div>
          </div>

          <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600 mb-1">Low Stock Items</p>
                <h3 className="text-3xl font-bold text-orange-600">{lowStockCount}</h3>
              </div>
              <div className="p-4 rounded-xl bg-orange-50">
                <AlertTriangle className="text-orange-500" size={28} />
              </div>
            </div>
          </div>

          <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600 mb-1">Out of Stock</p>
                <h3 className="text-3xl font-bold text-red-600">{outOfStockCount}</h3>
              </div>
              <div className="p-4 rounded-xl bg-red-50">
                <Warehouse className="text-red-500" size={28} />
              </div>
            </div>
          </div>
        </div>

        <div className="bg-white rounded-xl shadow-sm border border-gray-100">
          <div className="p-6 border-b border-gray-100">
            <div className="flex gap-3">
              <button
                onClick={() => setFilter('all')}
                className={`px-4 py-2 rounded-lg transition-colors ${filter === 'all' ? 'bg-[#00A3E0] text-white' : 'bg-gray-100 text-gray-700 hover:bg-gray-200'}`}
                data-testid="filter-all"
              >
                All Products
              </button>
              <button
                onClick={() => setFilter('low')}
                className={`px-4 py-2 rounded-lg transition-colors ${filter === 'low' ? 'bg-orange-500 text-white' : 'bg-gray-100 text-gray-700 hover:bg-gray-200'}`}
                data-testid="filter-low"
              >
                Low Stock
              </button>
              <button
                onClick={() => setFilter('out')}
                className={`px-4 py-2 rounded-lg transition-colors ${filter === 'out' ? 'bg-red-500 text-white' : 'bg-gray-100 text-gray-700 hover:bg-gray-200'}`}
                data-testid="filter-out"
              >
                Out of Stock
              </button>
            </div>
          </div>

          {loading ? (
            <div className="flex items-center justify-center h-64">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-[#00A3E0]"></div>
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="bg-[#00A3E0] text-white">
                  <tr>
                    <th className="px-6 py-4 text-left text-sm font-semibold">SKU</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Product Name</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Category</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Current Stock</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Min Stock</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Status</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Location</th>
                  </tr>
                </thead>
                <tbody>
                  {filteredProducts.map((product, index) => (
                    <tr key={product.id} className={index % 2 === 0 ? 'bg-white' : 'bg-gray-50'}>
                      <td className="px-6 py-4 font-mono text-sm">{product.sku}</td>
                      <td className="px-6 py-4 font-medium">{product.name}</td>
                      <td className="px-6 py-4 text-sm">{product.category_name}</td>
                      <td className="px-6 py-4 text-lg font-semibold">{product.stock}</td>
                      <td className="px-6 py-4 text-sm">{product.min_stock}</td>
                      <td className="px-6 py-4">
                        <StockStatus stock={product.stock} minStock={product.min_stock} />
                      </td>
                      <td className="px-6 py-4 text-sm">{product.warehouse_location || '-'}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
              
              {filteredProducts.length === 0 && (
                <div className="text-center py-12 text-gray-500">
                  <p>No products found</p>
                </div>
              )}
            </div>
          )}

          <div className="p-4 border-t border-gray-100 text-sm text-gray-600">
            Showing {filteredProducts.length} product(s)
          </div>
        </div>
      </div>
    </div>
  );
};

export default InventoryOverview;