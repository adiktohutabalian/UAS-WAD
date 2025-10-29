import React from 'react';
import Header from '../components/Header';

const LogisticsPage = ({ title, description }) => {
  return (
    <div className="flex-1 bg-gray-50">
      <Header title={title} breadcrumbs={['Logistics', title]} />
      <div className="p-8">
        <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-12 text-center">
          <div className="max-w-md mx-auto">
            <div className="w-20 h-20 bg-blue-50 rounded-full flex items-center justify-center mx-auto mb-4">
              <svg className="w-10 h-10 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
              </svg>
            </div>
            <h3 className="text-xl font-semibold mb-2">{title}</h3>
            <p className="text-gray-600">{description}</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export const PickingList = () => (
  <LogisticsPage 
    title="Picking List" 
    description="Generate and manage picking lists for warehouse operations. Orders ready for picking will appear here."
  />
);

export const PackingManagement = () => (
  <LogisticsPage 
    title="Packing Management" 
    description="Manage packing process for orders. Verify items, quality check, and prepare packages for shipping."
  />
);

export const ShippingManagement = () => (
  <LogisticsPage 
    title="Shipping Management" 
    description="Manage shipping labels, tracking numbers, and coordinate with courier services for delivery."
  />
);

export const WarehouseManagement = () => (
  <LogisticsPage 
    title="Warehouse Management" 
    description="Manage multiple warehouses, view stock per location, and transfer inventory between warehouses."
  />
);

export const InventoryReports = () => (
  <LogisticsPage 
    title="Inventory Reports" 
    description="View detailed inventory reports including stock valuation, turnover ratio, and fast/slow moving products."
  />
);