import React from 'react'
import { AlertCircle } from 'lucide-react'

export const ProtectedRoute = ({ children, requiredRole }) => {
  const user = JSON.parse(localStorage.getItem('user') || '{}')

  if (!user?.id) {
    return <Navigate to="/login" />
  }

  if (requiredRole && !requiredRole.includes(user.role)) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-center">
          <AlertCircle className="w-16 h-16 text-red-500 mx-auto mb-4" />
          <h1 className="text-2xl font-bold text-gray-800 mb-2">Access Denied</h1>
          <p className="text-gray-600">You don't have permission to access this page</p>
        </div>
      </div>
    )
  }

  return children
}

export const Sidebar = ({ isOpen, toggleSidebar, menuItems }) => {
  return (
    <aside
      className={`fixed left-0 top-0 h-screen bg-indigo-900 text-white transition-all duration-300 ${
        isOpen ? 'w-64' : 'w-20'
      } z-40`}
    >
      <div className="p-4 flex items-center justify-between">
        {isOpen && <h1 className="text-xl font-bold">CampusCore</h1>}
        <button onClick={toggleSidebar} className="text-white hover:bg-indigo-800 p-2 rounded">
          {isOpen ? '←' : '→'}
        </button>
      </div>
      <nav className="mt-8">
        {menuItems?.map((item) => (
          <a
            key={item.href}
            href={item.href}
            className="flex items-center gap-4 px-4 py-3 hover:bg-indigo-800 transition"
          >
            {item.icon}
            {isOpen && <span>{item.label}</span>}
          </a>
        ))}
      </nav>
    </aside>
  )
}

export const Topbar = ({ userName, onLogout }) => {
  return (
    <header className="bg-white shadow-md sticky top-0 z-30">
      <div className="flex items-center justify-between px-6 py-4 ml-20">
        <h2 className="text-lg font-semibold text-gray-800">Dashboard</h2>
        <div className="flex items-center gap-4">
          <div className="text-right">
            <p className="text-sm font-medium text-gray-800">{userName}</p>
            <p className="text-xs text-gray-500">Online</p>
          </div>
          <button
            onClick={onLogout}
            className="bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded transition"
          >
            Logout
          </button>
        </div>
      </div>
    </header>
  )
}

export const StatCard = ({ title, value, icon, color = 'blue' }) => {
  const colorClasses = {
    blue: 'bg-blue-50 text-blue-600 border-blue-200',
    green: 'bg-green-50 text-green-600 border-green-200',
    red: 'bg-red-50 text-red-600 border-red-200',
    purple: 'bg-purple-50 text-purple-600 border-purple-200',
  }

  return (
    <div className={`p-6 rounded-lg border-2 ${colorClasses[color]}`}>
      <div className="flex items-center justify-between">
        <div>
          <p className="text-gray-600 text-sm">{title}</p>
          <p className="text-3xl font-bold mt-2">{value}</p>
        </div>
        <div className="text-4xl opacity-20">{icon}</div>
      </div>
    </div>
  )
}

export const Table = ({ columns, data, onRowClick }) => {
  if (!data?.length) {
    return (
      <div className="text-center py-8 text-gray-500">
        No data available
      </div>
    )
  }

  return (
    <div className="overflow-x-auto">
      <table className="w-full">
        <thead className="bg-gray-100 border-b">
          <tr>
            {columns.map((col) => (
              <th key={col} className="px-6 py-3 text-left text-sm font-semibold text-gray-700">
                {col}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {data.map((row, idx) => (
            <tr
              key={idx}
              onClick={() => onRowClick?.(row)}
              className="border-b hover:bg-gray-50 cursor-pointer transition"
            >
              {columns.map((col) => (
                <td key={col} className="px-6 py-4 text-sm text-gray-700">
                  {row[col.toLowerCase()] || row[col] || '-'}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

export const Modal = ({ isOpen, title, children, onClose }) => {
  if (!isOpen) return null

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div className="bg-white rounded-lg max-w-md w-full mx-4">
        <div className="flex items-center justify-between p-6 border-b">
          <h3 className="text-lg font-semibold">{title}</h3>
          <button onClick={onClose} className="text-gray-500 hover:text-gray-700">
            ✕
          </button>
        </div>
        <div className="p-6">{children}</div>
      </div>
    </div>
  )
}

export const LoadingSkeleton = ({ count = 3 }) => {
  return (
    <div className="space-y-4">
      {Array.from({ length: count }).map((_, i) => (
        <div key={i} className="skeleton h-12 rounded" />
      ))}
    </div>
  )
}
