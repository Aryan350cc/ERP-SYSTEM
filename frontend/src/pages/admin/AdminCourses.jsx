import React, { useState, useEffect } from 'react'
import apiClient from '../../api/client'
import toast from 'react-hot-toast'
import { Table, LoadingSkeleton } from '../../components'

export default function AdminCourses() {
  const [courses, setCourses] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchCourses = async () => {
      try {
        const { data } = await apiClient.get('/admin/courses')
        if (data.success) {
          setCourses(data.data)
        }
      } catch (err) {
        toast.error('Failed to load courses')
      } finally {
        setLoading(false)
      }
    }

    fetchCourses()
  }, [])

  if (loading) return <LoadingSkeleton />

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold">Courses Management</h2>
        <button className="bg-blue-500 hover:bg-blue-600 text-white px-6 py-2 rounded transition">
          Add Course
        </button>
      </div>

      <div className="bg-white rounded-lg shadow overflow-hidden">
        <Table
          columns={['Name', 'Code', 'Semesters', 'Credits', 'Status']}
          data={courses.map(c => ({
            'Name': c.name,
            'Code': c.code,
            'Semesters': c.total_semesters,
            'Credits': c.credits,
            'Status': c.is_active ? 'Active' : 'Inactive',
          }))}
        />
      </div>
    </div>
  )
}
