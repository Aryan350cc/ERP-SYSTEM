import React, { useState, useEffect } from 'react'
import { Routes, Route } from 'react-router-dom'
import { useAuth } from '../../hooks'
import { Sidebar, Topbar, StatCard, LoadingSkeleton } from '../../components'
import apiClient from '../../api/client'
import toast from 'react-hot-toast'

export default function FacultyDashboard() {
  const { user, logout } = useAuth()
  const [sidebarOpen, setSidebarOpen] = useState(true)
  const [facultyData, setFacultyData] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchFacultyData = async () => {
      try {
        // Get current user's faculty profile
        const { data } = await apiClient.get('/auth/me')
        if (data.success) {
          setFacultyData(data.data.profile)
        }
      } catch (err) {
        toast.error('Failed to load faculty data')
      } finally {
        setLoading(false)
      }
    }

    fetchFacultyData()
  }, [])

  const handleLogout = async () => {
    await logout()
    window.location.href = '/login'
  }

  const menuItems = [
    { label: 'Dashboard', href: '/faculty', icon: '📊' },
    { label: 'Attendance', href: '/faculty/attendance', icon: '✓' },
    { label: 'Marks', href: '/faculty/marks', icon: '📝' },
    { label: 'My Subjects', href: '/faculty/subjects', icon: '📚' },
    { label: 'Timetable', href: '/faculty/timetable', icon: '📅' },
    { label: 'Notices', href: '/faculty/notices', icon: '📢' },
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
                <h1 className="text-3xl font-bold text-gray-800">Faculty Dashboard</h1>

                {loading ? (
                  <LoadingSkeleton count={4} />
                ) : facultyData ? (
                  <>
                    <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                      <StatCard title="Employee ID" value={facultyData.employee_id} icon="🆔" color="blue" />
                      <StatCard title="Designation" value={facultyData.designation} icon="👔" color="green" />
                      <StatCard title="Department" value={facultyData.department?.name} icon="🏢" color="purple" />
                      <StatCard title="Phone" value={facultyData.phone || 'N/A'} icon="📱" color="red" />
                    </div>

                    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                      <div className="bg-white p-6 rounded-lg shadow">
                        <h3 className="text-lg font-semibold mb-4">Professional Information</h3>
                        <div className="space-y-2 text-gray-700">
                          <p><strong>Email:</strong> {user?.email}</p>
                          <p><strong>Specialization:</strong> {facultyData.specialization || 'Not provided'}</p>
                          <p><strong>Office Location:</strong> {facultyData.office_location || 'Not provided'}</p>
                        </div>
                      </div>

                      <div className="bg-white p-6 rounded-lg shadow">
                        <h3 className="text-lg font-semibold mb-4">Faculty Actions</h3>
                        <div className="space-y-2">
                          <a href="/faculty/attendance" className="block px-4 py-2 bg-blue-100 text-blue-800 rounded hover:bg-blue-200 transition">
                            ✓ Mark Attendance
                          </a>
                          <a href="/faculty/marks" className="block px-4 py-2 bg-green-100 text-green-800 rounded hover:bg-green-200 transition">
                            📝 Upload Marks
                          </a>
                          <a href="/faculty/notices" className="block px-4 py-2 bg-purple-100 text-purple-800 rounded hover:bg-purple-200 transition">
                            📢 Post Announcements
                          </a>
                        </div>
                      </div>
                    </div>
                  </>
                ) : (
                  <div className="text-center py-8 text-gray-500">
                    Failed to load faculty data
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
