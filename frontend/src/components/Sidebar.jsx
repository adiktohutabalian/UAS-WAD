import React from 'react';
import { NavLink, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import {
  LayoutDashboard,
  Package,
  Warehouse,
  ShoppingCart,
  Truck,
  BarChart3,
  Settings,
  LogOut,
  ChevronRight
} from 'lucide-react';

const Sidebar = () => {
  const { logout, user } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  const navItems = [
    { path: '/dashboard', label: 'Dashboard', icon: LayoutDashboard },
    { 
      path: '/catalog',
      label: 'Catalog Management',
      icon: Package,
      subItems: [
        { path: '/catalog/products', label: 'Product List' },
        { path: '/catalog/add-product', label: 'Add Product' },
        { path: '/catalog/categories', label: 'Categories' }
      ]
    },
    {
      path: '/inventory',
      label: 'Inventory',
      icon: Warehouse,
      subItems: [
        { path: '/inventory/overview', label: 'Stock Overview' },
        { path: '/inventory/adjustment', label: 'Stock Adjustment' },
        { path: '/inventory/movement', label: 'Movement History' },
        { path: '/inventory/warehouses', label: 'Warehouses' }
      ]
    },
    {
      path: '/orders',
      label: 'Orders',
      icon: ShoppingCart,
      subItems: [
        { path: '/orders/all', label: 'All Orders' },
        { path: '/orders/pending', label: 'Pending' },
        { path: '/orders/processing', label: 'Processing' },
        { path: '/orders/ready-to-ship', label: 'Ready to Ship' }
      ]
    },
    {
      path: '/logistics',
      label: 'Logistics',
      icon: Truck,
      subItems: [
        { path: '/logistics/picking', label: 'Picking List' },
        { path: '/logistics/packing', label: 'Packing' },
        { path: '/logistics/shipping', label: 'Shipping' }
      ]
    },
    {
      path: '/reports',
      label: 'Reports',
      icon: BarChart3,
      subItems: [
        { path: '/reports/sales', label: 'Sales Reports' },
        { path: '/reports/inventory', label: 'Inventory Reports' }
      ]
    },
    { path: '/settings', label: 'Settings', icon: Settings }
  ];

  return (
    <div className="w-64 min-h-screen bg-[#00A3E0] text-white flex flex-col" data-testid="sidebar">
      <div className="p-6 border-b border-white/20">
        <h1 className="text-2xl font-bold" data-testid="app-logo">prasimax</h1>
        <p className="text-xs text-white/80 mt-1">Order Management System</p>
      </div>

      <nav className="flex-1 py-4 px-3 overflow-y-auto">
        {navItems.map((item) => (
          <div key={item.path} className="mb-2">
            {item.subItems ? (
              <details className="group">
                <summary className="flex items-center gap-3 px-4 py-3 rounded-lg cursor-pointer hover:bg-white/10 transition-colors list-none">
                  <item.icon size={20} />
                  <span className="flex-1 text-sm font-medium">{item.label}</span>
                  <ChevronRight size={16} className="group-open:rotate-90 transition-transform" />
                </summary>
                <div className="ml-4 mt-1 space-y-1">
                  {item.subItems.map((subItem) => (
                    <NavLink
                      key={subItem.path}
                      to={subItem.path}
                      className={({ isActive }) =>
                        `block px-4 py-2 rounded-lg text-sm transition-colors ${
                          isActive ? 'bg-white/20 font-medium' : 'hover:bg-white/10'
                        }`
                      }
                      data-testid={`nav-${subItem.path.replace(/\//g, '-')}`}
                    >
                      {subItem.label}
                    </NavLink>
                  ))}
                </div>
              </details>
            ) : (
              <NavLink
                to={item.path}
                className={({ isActive }) =>
                  `flex items-center gap-3 px-4 py-3 rounded-lg transition-colors ${
                    isActive ? 'bg-white/20 font-medium' : 'hover:bg-white/10'
                  }`
                }
                data-testid={`nav-${item.path.replace(/\//g, '-')}`}
              >
                <item.icon size={20} />
                <span className="text-sm">{item.label}</span>
              </NavLink>
            )}
          </div>
        ))}
      </nav>

      <div className="p-4 border-t border-white/20">
        <div className="mb-3 px-2">
          <p className="text-xs text-white/60">Logged in as</p>
          <p className="text-sm font-medium truncate">{user?.name}</p>
          <p className="text-xs text-white/70 capitalize">{user?.role}</p>
        </div>
        <button
          onClick={handleLogout}
          className="flex items-center gap-2 w-full px-4 py-2 rounded-lg hover:bg-white/10 transition-colors text-sm"
          data-testid="logout-button"
        >
          <LogOut size={18} />
          <span>Logout</span>
        </button>
      </div>
    </div>
  );
};

export default Sidebar;