import React, { useState, useEffect } from 'react'
import { useForm } from 'react-hook-form'
import { z } from 'zod'
import { zodResolver } from '@hookform/resolvers/zod'
import apiClient from '../../api/client'
import toast from 'react-hot-toast'
import { Table, Modal, LoadingSkeleton } from '../../components'

const studentSchema = z.object({
  name: z.string().min(2, 'Name is required'),
  email: z.string().email('Invalid email'),
  roll_no: z.string().min(1, 'Roll number is required'),
  branch: z.string().min(1, 'Branch is required'),
  semester: z.number().min(1, 'Semester is required'),
  batch: z.string().min(1, 'Batch is required'),
})

export default function AdminStudents() {
  const [students, setStudents] = useState([])
  const [loading, setLoading] = useState(true)
  const [modalOpen, setModalOpen] = useState(false)
  const [page, setPage] = useState(1)
  
  const { register, handleSubmit, reset, formState: { errors } } = useForm({
    resolver: zodResolver(studentSchema),
  })

  useEffect(() => {
    const fetchStudents = async () => {
      try {
        const { data } = await apiClient.get(`/students?page=${page}`)
        if (data.success) {
          setStudents(data.data.items)
        }
      } catch (err) {
        toast.error('Failed to load students')
      } finally {
        setLoading(false)
      }
    }

    fetchStudents()
  }, [page])

  const onSubmit = async (data) => {
    try {
      await apiClient.post('/students', data)
      toast.success('Student created successfully')
      setModalOpen(false)
      reset()
      setPage(1)
    } catch (err) {
      toast.error(err.response?.data?.message || 'Failed to create student')
    }
  }

  if (loading) return <LoadingSkeleton />

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold">Students Management</h2>
        <button
          onClick={() => setModalOpen(true)}
          className="bg-blue-500 hover:bg-blue-600 text-white px-6 py-2 rounded transition"
        >
          Add Student
        </button>
      </div>

      <div className="bg-white rounded-lg shadow overflow-hidden">
        <Table
          columns={['Name', 'Email', 'Roll No', 'Branch', 'Semester', 'Batch']}
          data={students.map(s => ({
            'Name': s.user?.name,
            'Email': s.user?.email,
            'Roll No': s.roll_no,
            'Branch': s.branch,
            'Semester': s.semester,
            'Batch': s.batch,
          }))}
        />
      </div>

      <Modal isOpen={modalOpen} title="Add New Student" onClose={() => setModalOpen(false)}>
        <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
          <input {...register('name')} placeholder="Full Name" className="w-full px-3 py-2 border rounded" />
          {errors.name && <p className="text-red-500 text-sm">{errors.name.message}</p>}
          
          <input {...register('email')} placeholder="Email" className="w-full px-3 py-2 border rounded" />
          {errors.email && <p className="text-red-500 text-sm">{errors.email.message}</p>}
          
          <input {...register('roll_no')} placeholder="Roll No" className="w-full px-3 py-2 border rounded" />
          {errors.roll_no && <p className="text-red-500 text-sm">{errors.roll_no.message}</p>}
          
          <input {...register('branch')} placeholder="Branch" className="w-full px-3 py-2 border rounded" />
          {errors.branch && <p className="text-red-500 text-sm">{errors.branch.message}</p>}
          
          <input {...register('semester', { valueAsNumber: true })} type="number" placeholder="Semester" className="w-full px-3 py-2 border rounded" />
          {errors.semester && <p className="text-red-500 text-sm">{errors.semester.message}</p>}
          
          <input {...register('batch')} placeholder="Batch (e.g., 2024-25)" className="w-full px-3 py-2 border rounded" />
          {errors.batch && <p className="text-red-500 text-sm">{errors.batch.message}</p>}

          <button type="submit" className="w-full bg-blue-500 hover:bg-blue-600 text-white py-2 rounded transition">
            Create Student
          </button>
        </form>
      </Modal>
    </div>
  )
}
