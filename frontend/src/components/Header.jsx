import React from 'react';
import { Bell } from 'lucide-react';

const Header = ({ title, breadcrumbs = [] }) => {
  return (
    <div className="bg-white border-b border-gray-200 px-8 py-4" data-testid="header">
      <div className="flex items-center justify-between">
        <div>
          {breadcrumbs.length > 0 && (
            <div className="flex items-center gap-2 text-sm text-gray-500 mb-1">
              {breadcrumbs.map((crumb, index) => (
                <React.Fragment key={index}>
                  {index > 0 && <span>/</span>}
                  <span className={index === breadcrumbs.length - 1 ? 'text-gray-900 font-medium' : ''}>
                    {crumb}
                  </span>
                </React.Fragment>
              ))}
            </div>
          )}
          <h2 className="text-2xl font-semibold text-gray-900" data-testid="page-title">{title}</h2>
        </div>
        <button className="relative p-2 rounded-lg hover:bg-gray-100 transition-colors">
          <Bell size={20} className="text-gray-600" />
          <span className="absolute top-1 right-1 w-2 h-2 bg-orange-500 rounded-full"></span>
        </button>
      </div>
    </div>
  );
};

export default Header;