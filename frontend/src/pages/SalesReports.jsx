import React, { useState, useEffect } from 'react';
import Header from '../components/Header';
import api from '../utils/api';
import { BarChart, Bar, LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import { Calendar } from 'lucide-react';
import { toast } from 'sonner';

const SalesReports = () => {
  const [reportData, setReportData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [dateRange, setDateRange] = useState('30d');

  useEffect(() => {
    fetchReport();
  }, [dateRange]);

  const fetchReport = async () => {
    try {
      const response = await api.get('/reports/sales');
      setReportData(response.data);
    } catch (error) {
      toast.error('Failed to fetch report');
    } finally {
      setLoading(false);
    }
  };

  const COLORS = ['#00A3E0', '#FF6B35', '#4ECDC4', '#FFD93D'];

  if (loading || !reportData) {
    return (
      <div className="flex-1">
        <Header title="Sales Reports" breadcrumbs={['Reports', 'Sales']} />
        <div className="p-8 flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-[#00A3E0]"></div>
        </div>
      </div>
    );
  }

  const dailySalesData = Object.entries(reportData.daily_sales || {}).map(([date, sales]) => ({
    date,
    sales
  })).slice(-14);

  return (
    <div className="flex-1 bg-gray-50">
      <Header title="Sales Reports" breadcrumbs={['Reports', 'Sales']} />
      
      <div className="p-8 space-y-6">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
            <p className="text-sm text-gray-600 mb-1">Total Sales</p>
            <h3 className="text-3xl font-bold text-gray-900">Rp {(reportData.total_sales || 0).toLocaleString()}</h3>
          </div>
          <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
            <p className="text-sm text-gray-600 mb-1">Total Orders</p>
            <h3 className="text-3xl font-bold text-gray-900">{reportData.total_orders || 0}</h3>
          </div>
          <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
            <p className="text-sm text-gray-600 mb-1">Average Order Value</p>
            <h3 className="text-3xl font-bold text-gray-900">Rp {(reportData.average_order_value || 0).toLocaleString()}</h3>
          </div>
        </div>

        <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100">
          <h3 className="text-lg font-semibold mb-6">Daily Sales Trend (Last 14 Days)</h3>
          <div className="h-80">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={dailySalesData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="date" />
                <YAxis />
                <Tooltip formatter={(value) => `Rp ${value.toLocaleString()}`} />
                <Bar dataKey="sales" fill="#00A3E0" radius={[8, 8, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
};

export default SalesReports;