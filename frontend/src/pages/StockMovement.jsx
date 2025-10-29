import React, { useState, useEffect } from 'react';
import Header from '../components/Header';
import api from '../utils/api';
import { ArrowUpCircle, ArrowDownCircle, RefreshCw } from 'lucide-react';

const StockMovement = () => {
  const [movements, setMovements] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchMovements();
  }, []);

  const fetchMovements = async () => {
    try {
      const response = await api.get('/stock/movements');
      setMovements(response.data);
    } catch (error) {
      console.error('Failed to fetch movements');
    } finally {
      setLoading(false);
    }
  };

  const MovementIcon = ({ type }) => {
    if (type === 'in') return <ArrowDownCircle className="text-green-600" size={20} />;
    if (type === 'out') return <ArrowUpCircle className="text-red-600" size={20} />;
    return <RefreshCw className="text-blue-600" size={20} />;
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleString('id-ID');
  };

  return (
    <div className="flex-1 bg-gray-50">
      <Header title="Stock Movement History" breadcrumbs={['Inventory', 'Movement History']} />
      
      <div className="p-8">
        <div className="bg-white rounded-xl shadow-sm border border-gray-100">
          {loading ? (
            <div className="flex items-center justify-center h-64">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-[#00A3E0]"></div>
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="bg-[#00A3E0] text-white">
                  <tr>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Date</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Type</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">SKU</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Product</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Quantity</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Reason/Reference</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">User</th>
                  </tr>
                </thead>
                <tbody>
                  {movements.map((movement, index) => (
                    <tr key={movement.id} className={index % 2 === 0 ? 'bg-white' : 'bg-gray-50'}>
                      <td className="px-6 py-4 text-sm">{formatDate(movement.created_at)}</td>
                      <td className="px-6 py-4">
                        <div className="flex items-center gap-2">
                          <MovementIcon type={movement.movement_type} />
                          <span className="capitalize text-sm">{movement.movement_type}</span>
                        </div>
                      </td>
                      <td className="px-6 py-4 font-mono text-sm">{movement.sku}</td>
                      <td className="px-6 py-4 font-medium">{movement.product_name}</td>
                      <td className="px-6 py-4">
                        <span className={`font-semibold ${
                          movement.movement_type === 'in' ? 'text-green-600' :
                          movement.movement_type === 'out' ? 'text-red-600' :
                          'text-blue-600'
                        }`}>
                          {movement.movement_type === 'in' ? '+' : movement.movement_type === 'out' ? '-' : ''}{movement.quantity}
                        </span>
                      </td>
                      <td className="px-6 py-4 text-sm">
                        {movement.reason || movement.reference || '-'}
                      </td>
                      <td className="px-6 py-4 text-sm">{movement.user_name}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
              
              {movements.length === 0 && (
                <div className="text-center py-12 text-gray-500">
                  <p>No stock movements yet</p>
                </div>
              )}
            </div>
          )}

          <div className="p-4 border-t border-gray-100 text-sm text-gray-600">
            Showing {movements.length} movement(s)
          </div>
        </div>
      </div>
    </div>
  );
};

export default StockMovement;