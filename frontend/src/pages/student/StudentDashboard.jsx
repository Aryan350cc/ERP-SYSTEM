import React, { useState, useEffect } from 'react'
import { Routes, Route } from 'react-router-dom'
import { useAuth } from '../../hooks'
import apiClient from '../../api/client'
import toast from 'react-hot-toast'
import { Sidebar, Topbar, StatCard, LoadingSkeleton } from '../../components'
import { BookOpen, BarChart3, DollarSign, Calendar } from 'lucide-react'

export default function StudentDashboard() {
  const { user, logout } = useAuth()
  const [sidebarOpen, setSidebarOpen] = useState(true)
  const [studentData, setStudentData] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchStudentData = async () => {
      try {
        const { data } = await apiClient.get(`/students/${user?.profile?.id}`)
        if (data.success) {
          setStudentData(data.data)
        }
      } catch (err) {
        toast.error('Failed to load student data')
      } finally {
        setLoading(false)
      }
    }

    if (user?.profile?.id) {
      fetchStudentData()
    }
  }, [user])

  const handleLogout = async () => {
    await logout()
    window.location.href = '/login'
  }

  const menuItems = [
    { label: 'Dashboard', href: '/student', icon: '📊' },
    { label: 'Attendance', href: '/student/attendance', icon: '✓' },
    { label: 'Marks', href: '/student/marks', icon: '📝' },
    { label: 'Timetable', href: '/student/timetable', icon: '📅' },
    { label: 'Fees', href: '/student/fees', icon: '💰' },
    { label: 'Notices', href: '/student/notices', icon: '📢' },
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
                <h1 className="text-3xl font-bold text-gray-800">Student Dashboard</h1>

                {loading ? (
                  <LoadingSkeleton count={4} />
                ) : studentData ? (
                  <>
                    <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                      <StatCard title="Roll No" value={studentData.roll_no} icon="🆔" color="blue" />
                      <StatCard title="Branch" value={studentData.branch} icon="🏢" color="green" />
                      <StatCard title="Current Semester" value={studentData.semester} icon="📚" color="purple" />
                      <StatCard title="Batch" value={studentData.batch} icon="👥" color="red" />
                    </div>

                    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                      <div className="bg-white p-6 rounded-lg shadow">
                        <h3 className="text-lg font-semibold mb-4">Academic Information</h3>
                        <div className="space-y-2 text-gray-700">
                          <p><strong>Email:</strong> {user?.email}</p>
                          <p><strong>Phone:</strong> {studentData.phone || 'Not provided'}</p>
                          <p><strong>Guardian:</strong> {studentData.guardian_name || 'Not provided'}</p>
                        </div>
                      </div>

                      <div className="bg-white p-6 rounded-lg shadow">
                        <h3 className="text-lg font-semibold mb-4">Quick Links</h3>
                        <div className="space-y-2">
                          <a href="/student/attendance" className="block px-4 py-2 bg-blue-100 text-blue-800 rounded hover:bg-blue-200 transition">
                            📊 View Attendance
                          </a>
                          <a href="/student/marks" className="block px-4 py-2 bg-green-100 text-green-800 rounded hover:bg-green-200 transition">
                            📝 Check Marks
                          </a>
                          <a href="/student/fees" className="block px-4 py-2 bg-purple-100 text-purple-800 rounded hover:bg-purple-200 transition">
                            💰 Fee Status
                          </a>
                        </div>
                      </div>
                    </div>
                  </>
                ) : (
                  <div className="text-center py-8 text-gray-500">
                    Failed to load student data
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
