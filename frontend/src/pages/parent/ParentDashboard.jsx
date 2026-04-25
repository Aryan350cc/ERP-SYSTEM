import React, { useState, useEffect } from 'react'
import { Routes, Route } from 'react-router-dom'
import { useAuth } from '../../hooks'
import { Sidebar, Topbar, StatCard, LoadingSkeleton } from '../../components'
import apiClient from '../../api/client'
import toast from 'react-hot-toast'

export default function ParentDashboard() {
  const { user, logout } = useAuth()
  const [sidebarOpen, setSidebarOpen] = useState(true)
  const [childData, setChildData] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchChildData = async () => {
      try {
        // Get parent's child profile
        const { data } = await apiClient.get('/auth/me')
        if (data.success && data.data.profile) {
          setChildData(data.data.profile)
        }
      } catch (err) {
        toast.error('Failed to load child data')
      } finally {
        setLoading(false)
      }
    }

    fetchChildData()
  }, [])

  const handleLogout = async () => {
    await logout()
    window.location.href = '/login'
  }

  const menuItems = [
    { label: 'Dashboard', href: '/parent', icon: '📊' },
    { label: 'Attendance', href: '/parent/attendance', icon: '✓' },
    { label: 'Marks', href: '/parent/marks', icon: '📝' },
    { label: 'Fees', href: '/parent/fees', icon: '💰' },
    { label: 'Notices', href: '/parent/notices', icon: '📢' },
  ]

  return (
    <div className="flex">
      <Sidebar isOpen={sidebarOpen} toggleSidebar={() => setSidebarOpen(!sidebarOpen)} menuItems={menuItems} />
      
      <div className={`flex-1 transition-all duration-300 ${sidebarOpen ? 'ml-64' : 'ml-20'}`}>
        <Topbar userName={user?.name} onLogout={handleLogout} />

        <main className="p-6 bg-gray-50 min-h-screen">
          <Routes>
            <Route path="/" element={
              <div className="space-y-6">
                <h1 className="text-3xl font-bold text-gray-800">Parent Dashboard</h1>

                {loading ? (
                  <LoadingSkeleton count={4} />
                ) : childData ? (
                  <>
                    <div className="bg-blue-50 border-l-4 border-blue-500 p-4 mb-6">
                      <p className="text-blue-800">
                        <strong>Important:</strong> This is a read-only portal. You can view your child's academic information, attendance, marks, and fee status.
                      </p>
                    </div>

                    <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                      <StatCard title="Child's Roll No" value={childData.roll_no} icon="🆔" color="blue" />
                      <StatCard title="Branch" value={childData.branch} icon="🏢" color="green" />
                      <StatCard title="Semester" value={childData.semester} icon="📚" color="purple" />
                      <StatCard title="Batch" value={childData.batch} icon="👥" color="red" />
                    </div>

                    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                      <div className="bg-white p-6 rounded-lg shadow">
                        <h3 className="text-lg font-semibold mb-4">Child's Information</h3>
                        <div className="space-y-2 text-gray-700">
                          <p><strong>Name:</strong> {childData.user?.name}</p>
                          <p><strong>Email:</strong> {childData.user?.email}</p>
                          <p><strong>Phone:</strong> {childData.phone || 'Not provided'}</p>
                        </div>
                      </div>

                      <div className="bg-white p-6 rounded-lg shadow">
                        <h3 className="text-lg font-semibold mb-4">View Information</h3>
                        <div className="space-y-2">
                          <a href="/parent/attendance" className="block px-4 py-2 bg-blue-100 text-blue-800 rounded hover:bg-blue-200 transition">
                            ✓ Attendance
                          </a>
                          <a href="/parent/marks" className="block px-4 py-2 bg-green-100 text-green-800 rounded hover:bg-green-200 transition">
                            📝 Marks & CGPA
                          </a>
                          <a href="/parent/fees" className="block px-4 py-2 bg-purple-100 text-purple-800 rounded hover:bg-purple-200 transition">
                            💰 Fee Status
                          </a>
                        </div>
                      </div>
                    </div>
                  </>
                ) : (
                  <div className="text-center py-8 text-gray-500">
                    Failed to load child data
                  </div>
                )}
              </div>
            } />
          </Routes>
        </main>
      </div>
    </div>
  )
}
