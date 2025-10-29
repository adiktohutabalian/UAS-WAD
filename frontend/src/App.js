import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import Sidebar from './components/Sidebar';
import './App.css';

// Pages
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import ProductList from './pages/ProductList';
import ProductForm from './pages/ProductForm';
import Categories from './pages/Categories';
import OrderList from './pages/OrderList';
import OrderDetail from './pages/OrderDetail';
import InventoryOverview from './pages/InventoryOverview';
import StockAdjustment from './pages/StockAdjustment';
import StockMovement from './pages/StockMovement';
import SalesReports from './pages/SalesReports';
import Settings from './pages/Settings';
import {
  PickingList,
  PackingManagement,
  ShippingManagement,
  WarehouseManagement,
  InventoryReports
} from './pages/LogisticsPages';

const ProtectedRoute = ({ children }) => {
  const { user, loading } = useAuth();

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-[#00A3E0]"></div>
      </div>
    );
  }

  if (!user) {
    return <Navigate to="/login" replace />;
  }

  return (
    <div className="flex min-h-screen">
      <Sidebar />
      <div className="flex-1 overflow-auto">{children}</div>
    </div>
  );
};

const AppRoutes = () => {
  const { user } = useAuth();

  return (
    <Routes>
      <Route path="/login" element={user ? <Navigate to="/dashboard" replace /> : <Login />} />
      
      <Route path="/dashboard" element={<ProtectedRoute><Dashboard /></ProtectedRoute>} />
      
      {/* Catalog Routes */}
      <Route path="/catalog/products" element={<ProtectedRoute><ProductList /></ProtectedRoute>} />
      <Route path="/catalog/add-product" element={<ProtectedRoute><ProductForm /></ProtectedRoute>} />
      <Route path="/catalog/edit-product/:id" element={<ProtectedRoute><ProductForm /></ProtectedRoute>} />
      <Route path="/catalog/products/:id" element={<ProtectedRoute><ProductForm /></ProtectedRoute>} />
      <Route path="/catalog/categories" element={<ProtectedRoute><Categories /></ProtectedRoute>} />
      
      {/* Inventory Routes */}
      <Route path="/inventory/overview" element={<ProtectedRoute><InventoryOverview /></ProtectedRoute>} />
      <Route path="/inventory/adjustment" element={<ProtectedRoute><StockAdjustment /></ProtectedRoute>} />
      <Route path="/inventory/movement" element={<ProtectedRoute><StockMovement /></ProtectedRoute>} />
      <Route path="/inventory/warehouses" element={<ProtectedRoute><WarehouseManagement /></ProtectedRoute>} />
      
      {/* Order Routes */}
      <Route path="/orders/all" element={<ProtectedRoute><OrderList /></ProtectedRoute>} />
      <Route path="/orders/pending" element={<ProtectedRoute><OrderList /></ProtectedRoute>} />
      <Route path="/orders/processing" element={<ProtectedRoute><OrderList /></ProtectedRoute>} />
      <Route path="/orders/ready-to-ship" element={<ProtectedRoute><OrderList /></ProtectedRoute>} />
      <Route path="/orders/:id" element={<ProtectedRoute><OrderDetail /></ProtectedRoute>} />
      
      {/* Logistics Routes */}
      <Route path="/logistics/picking" element={<ProtectedRoute><PickingList /></ProtectedRoute>} />
      <Route path="/logistics/packing" element={<ProtectedRoute><PackingManagement /></ProtectedRoute>} />
      <Route path="/logistics/shipping" element={<ProtectedRoute><ShippingManagement /></ProtectedRoute>} />
      
      {/* Reports Routes */}
      <Route path="/reports/sales" element={<ProtectedRoute><SalesReports /></ProtectedRoute>} />
      <Route path="/reports/inventory" element={<ProtectedRoute><InventoryReports /></ProtectedRoute>} />
      
      {/* Settings */}
      <Route path="/settings" element={<ProtectedRoute><Settings /></ProtectedRoute>} />
      
      {/* Default redirect */}
      <Route path="/" element={<Navigate to="/dashboard" replace />} />
      <Route path="*" element={<Navigate to="/dashboard" replace />} />
    </Routes>
  );
};

function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <AppRoutes />
      </BrowserRouter>
    </AuthProvider>
  );
}

export default App;