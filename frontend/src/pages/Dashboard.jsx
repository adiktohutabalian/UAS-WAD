import React, { useState, useEffect } from 'react';
import Header from '../components/Header';
import api from '../utils/api';
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { Package, TrendingUp, AlertTriangle, ShoppingCart, DollarSign } from 'lucide-react';

const Dashboard = () => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const response = await api.get('/dashboard/stats');
      setStats(response.data);
    } catch (error) {
      console.error('Failed to fetch stats:', error);
    } finally {
      setLoading(false);
    }
  };

  const StatCard = ({ title, value, icon: Icon, color, subtitle }) => (
    <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100" data-testid={`stat-${title.toLowerCase().replace(/\s/g, '-')}`}>
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm text-gray-600 mb-1">{title}</p>
          <h3 className="text-3xl font-bold text-gray-900">{value}</h3>
          {subtitle && <p className="text-xs text-gray-500 mt-1">{subtitle}</p>}
        </div>
        <div className={`p-4 rounded-xl bg-${color}-50`}>
          <Icon className={`text-${color}-500`} size={28} />
        </div>
      </div>
    </div>
  );

  if (loading) {
    return (
      <div className="flex-1">
        <Header title="Dashboard" breadcrumbs={['Dashboard']} />
        <div className="p-8">
          <div className="flex items-center justify-center h-64">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-[#00A3E0]"></div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="flex-1 bg-gray-50">
      <Header title="Dashboard" breadcrumbs={['Dashboard']} />
      
      <div className="p-8">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <StatCard
            title="Total Products"
            value={stats?.total_products || 0}
            icon={Package}
            color="blue"
          />
          <StatCard
            title="Low Stock Items"
            value={stats?.low_stock_items || 0}
            icon={AlertTriangle}
            color="orange"
            subtitle={`${stats?.out_of_stock_items || 0} out of stock`}
          />
          <StatCard
            title="Pending Orders"
            value={stats?.pending_orders || 0}
            icon={ShoppingCart}
            color="purple"
            subtitle={`${stats?.processing_orders || 0} processing`}
          />
          <StatCard
            title="Stock Value"
            value={`Rp ${(stats?.total_stock_value || 0).toLocaleString()}`}
            icon={DollarSign}
            color="green"
          />
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
            <h3 className="text-lg font-semibold mb-4">Sales Overview (30 Days)</h3>
            <div className="h-64">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={[
                  { name: 'Week 1', sales: stats?.total_sales_30d ? stats.total_sales_30d * 0.2 : 0 },
                  { name: 'Week 2', sales: stats?.total_sales_30d ? stats.total_sales_30d * 0.25 : 0 },
                  { name: 'Week 3', sales: stats?.total_sales_30d ? stats.total_sales_30d * 0.28 : 0 },
                  { name: 'Week 4', sales: stats?.total_sales_30d ? stats.total_sales_30d * 0.27 : 0 },
                ]}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="name" />
                  <YAxis />
                  <Tooltip formatter={(value) => `Rp ${value.toLocaleString()}`} />
                  <Bar dataKey="sales" fill="#00A3E0" radius={[8, 8, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
            <h3 className="text-lg font-semibold mb-4">Order Trend</h3>
            <div className="h-64">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={[
                  { name: 'Mon', orders: 12 },
                  { name: 'Tue', orders: 19 },
                  { name: 'Wed', orders: 15 },
                  { name: 'Thu', orders: 22 },
                  { name: 'Fri', orders: 28 },
                  { name: 'Sat', orders: 25 },
                  { name: 'Sun', orders: 18 },
                ]}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="name" />
                  <YAxis />
                  <Tooltip />
                  <Line type="monotone" dataKey="orders" stroke="#00A3E0" strokeWidth={3} dot={{ fill: '#00A3E0', r: 5 }} />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>
        </div>

        <div className="mt-6 bg-gradient-to-r from-[#00A3E0] to-[#0092c9] rounded-xl p-6 text-white">
          <div className="flex items-center justify-between">
            <div>
              <h3 className="text-xl font-semibold mb-2">Total Sales (30 Days)</h3>
              <p className="text-3xl font-bold">Rp {(stats?.total_sales_30d || 0).toLocaleString()}</p>
            </div>
            <TrendingUp size={48} className="opacity-80" />
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;