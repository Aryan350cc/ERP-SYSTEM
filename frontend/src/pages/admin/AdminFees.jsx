import React, { useState, useEffect } from 'react'
import apiClient from '../../api/client'
import toast from 'react-hot-toast'
import { Table, LoadingSkeleton } from '../../components'
import { getFeeStatusColor, formatDate } from '../../utils/helpers'

export default function AdminFees() {
  const [fees, setFees] = useState([])
  const [loading, setLoading] = useState(true)
  const [summary, setSummary] = useState({ total_due: 0, total_collected: 0 })

  useEffect(() => {
    const fetchFees = async () => {
      try {
        const { data } = await apiClient.get('/fees/pending')
        if (data.success) {
          setFees(data.data.fees)
          
          const totalDue = data.data.fees.reduce((sum, f) => sum + (f.amount - f.amount_paid), 0)
          const totalCollected = data.data.fees.reduce((sum, f) => sum + f.amount_paid, 0)
          setSummary({ total_due: totalDue, total_collected: totalCollected })
        }
      } catch (err) {
        toast.error('Failed to load fees')
      } finally {
        setLoading(false)
      }
    }

    fetchFees()
  }, [])

  if (loading) return <LoadingSkeleton />

  return (
    <div className="space-y-6">
      <h2 className="text-2xl font-bold">Fee Management</h2>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="bg-green-50 p-6 rounded-lg border-l-4 border-green-500">
          <p className="text-gray-600 text-sm">Total Collected</p>
          <p className="text-3xl font-bold text-green-600">₹{summary.total_collected.toLocaleString()}</p>
        </div>
        <div className="bg-red-50 p-6 rounded-lg border-l-4 border-red-500">
          <p className="text-gray-600 text-sm">Total Due</p>
          <p className="text-3xl font-bold text-red-600">₹{summary.total_due.toLocaleString()}</p>
        </div>
        <div className="bg-blue-50 p-6 rounded-lg border-l-4 border-blue-500">
          <p className="text-gray-600 text-sm">Pending Records</p>
          <p className="text-3xl font-bold text-blue-600">{fees.length}</p>
        </div>
      </div>

      <div className="bg-white rounded-lg shadow overflow-hidden">
        <Table
          columns={['Student', 'Amount', 'Paid', 'Due Date', 'Status', 'Fee Type']}
          data={fees.map(f => ({
            'Student': f.student_id,
            'Amount': `₹${f.amount}`,
            'Paid': `₹${f.amount_paid}`,
            'Due Date': formatDate(f.due_date),
            'Status': f.status,
            'Fee Type': f.fee_type,
          }))}
        />
      </div>
    </div>
  )
}
