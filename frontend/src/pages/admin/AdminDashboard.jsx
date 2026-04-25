import React, { useState, useEffect } from 'react'
import { Routes, Route, Link } from 'react-router-dom'
import { BarChart, Bar, LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts'
import { Users, BookOpen, Building2, DollarSign, Menu, LogOut } from 'lucide-react'
import { useAuth } from '../../hooks'
import { Sidebar, Topbar, StatCard, LoadingSkeleton } from '../../components'
import apiClient from '../../api/client'
import toast from 'react-hot-toast'
import AdminStudents from './AdminStudents'
import AdminFaculty from './AdminFaculty'
import AdminCourses from './AdminCourses'
import AdminFees from './AdminFees'

export default function AdminDashboard() {
  const { user, logout } = useAuth()
  const [sidebarOpen, setSidebarOpen] = useState(true)
  const [stats, setStats] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const { data } = await apiClient.get('/admin/dashboard')
        if (data.success) {
          setStats(data.data)
        }
      } catch (err) {
        toast.error('Failed to load dashboard stats')
      } finally {
        setLoading(false)
      }
    }

    fetchStats()
  }, [])

  const handleLogout = async () => {
    await logout()
    window.location.href = '/login'
  }

  const menuItems = [
    { label: 'Dashboard', href: '/admin', icon: '📊' },
    { label: 'Students', href: '/admin/students', icon: '👨‍🎓' },
    { label: 'Faculty', href: '/admin/faculty', icon: '👨‍🏫' },
    { label: 'Courses', href: '/admin/courses', icon: '📚' },
    { label: 'Fees', href: '/admin/fees', icon: '💰' },
    { label: 'Timetable', href: '/admin/timetable', icon: '📅' },
    { label: 'Reports', href: '/admin/reports', icon: '📈' },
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
                <h1 className="text-3xl font-bold text-gray-800">Admin Dashboard</h1>

                {loading ? (
                  <LoadingSkeleton count={4} />
                ) : stats ? (
                  <>
                    <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                      <StatCard title="Total Students" value={stats.total_students} icon="👨‍🎓" color="blue" />
                      <StatCard title="Total Faculty" value={stats.total_faculty} icon="👨‍🏫" color="green" />
                      <StatCard title="Departments" value={stats.total_departments} icon="🏢" color="purple" />
                      <StatCard title="Unpaid Fees" value={`₹${stats.unpaid_fees.toLocaleString()}`} icon="💰" color="red" />
                    </div>

                    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                      <div className="bg-white p-6 rounded-lg shadow">
                        <h3 className="text-lg font-semibold mb-4">Attendance Distribution (Last 7 days)</h3>
                        <ResponsiveContainer width="100%" height={300}>
                          <PieChart>
                            <Pie
                              data={Object.entries(stats.attendance_summary).map(([status, count]) => ({
                                name: status,
                                value: count,
                              }))}
                              cx="50%"
                              cy="50%"
                              labelLine={false}
                              label={({ name, value }) => `${name}: ${value}`}
                              outerRadius={80}
                              fill="#8884d8"
                              dataKey="value"
                            >
                              <Cell fill="#10B981" />
                              <Cell fill="#F43F5E" />
                              <Cell fill="#F59E0B" />
                            </Pie>
                            <Tooltip />
                          </PieChart>
                        </ResponsiveContainer>
                      </div>

                      <div className="bg-white p-6 rounded-lg shadow">
                        <h3 className="text-lg font-semibold mb-4">Quick Actions</h3>
                        <div className="space-y-2">
                          <Link to="/admin/students/new" className="block w-full bg-blue-500 hover:bg-blue-600 text-white px-4 py-2 rounded transition">
                            Add New Student
                          </Link>
                          <Link to="/admin/faculty/new" className="block w-full bg-green-500 hover:bg-green-600 text-white px-4 py-2 rounded transition">
                            Add New Faculty
                          </Link>
                          <Link to="/admin/fees" className="block w-full bg-purple-500 hover:bg-purple-600 text-white px-4 py-2 rounded transition">
                            Manage Fees
                          </Link>
                        </div>
                      </div>
                    </div>
                  </>
                ) : (
                  <div className="text-center py-8 text-gray-500">
                    Failed to load dashboard data
                  </div>
                )}
              </div>
            } />

            <Route path="/students/*" element={<AdminStudents />} />
            <Route path="/faculty/*" element={<AdminFaculty />} />
            <Route path="/courses/*" element={<AdminCourses />} />
            <Route path="/fees/*" element={<AdminFees />} />
          </Routes>
        </main>
      </div>
    </div>
  )
}
