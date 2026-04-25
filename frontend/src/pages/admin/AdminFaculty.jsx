import React, { useState, useEffect } from 'react'
import apiClient from '../../api/client'
import toast from 'react-hot-toast'
import { Table, LoadingSkeleton } from '../../components'

export default function AdminFaculty() {
  const [faculty, setFaculty] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchFaculty = async () => {
      try {
        const { data } = await apiClient.get('/faculty')
        if (data.success) {
          setFaculty(data.data.items)
        }
      } catch (err) {
        toast.error('Failed to load faculty')
      } finally {
        setLoading(false)
      }
    }

    fetchFaculty()
  }, [])

  if (loading) return <LoadingSkeleton />

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold">Faculty Management</h2>
        <button className="bg-green-500 hover:bg-green-600 text-white px-6 py-2 rounded transition">
          Add Faculty
        </button>
      </div>

      <div className="bg-white rounded-lg shadow overflow-hidden">
        <Table
          columns={['Name', 'Email', 'Employee ID', 'Department', 'Designation']}
          data={faculty.map(f => ({
            'Name': f.user?.name,
            'Email': f.user?.email,
            'Employee ID': f.employee_id,
            'Department': f.department?.name,
            'Designation': f.designation,
          }))}
        />
      </div>
    </div>
  )
}
