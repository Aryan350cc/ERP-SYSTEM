import { format, parse } from 'date-fns'

export const formatDate = (dateString) => {
  if (!dateString) return ''
  try {
    return format(new Date(dateString), 'dd MMM yyyy')
  } catch {
    return dateString
  }
}

export const formatDateTime = (dateString) => {
  if (!dateString) return ''
  try {
    return format(new Date(dateString), 'dd MMM yyyy HH:mm')
  } catch {
    return dateString
  }
}

export const formatTime = (timeString) => {
  if (!timeString) return ''
  try {
    return format(parse(timeString, 'HH:mm:ss', new Date()), 'HH:mm')
  } catch {
    return timeString
  }
}

export const exportToCSV = (data, filename = 'export.csv') => {
  const headers = Object.keys(data[0])
  const csv = [
    headers.join(','),
    ...data.map(row =>
      headers.map(header => JSON.stringify(row[header])).join(',')
    )
  ].join('\n')

  const blob = new Blob([csv], { type: 'text/csv' })
  const url = window.URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = filename
  link.click()
  window.URL.revokeObjectURL(url)
}

export const getAttendanceColor = (percentage) => {
  if (percentage >= 75) return 'bg-green-100 text-green-800'
  if (percentage >= 60) return 'bg-yellow-100 text-yellow-800'
  return 'bg-red-100 text-red-800'
}

export const getGradeColor = (grade) => {
  const gradeColors = {
    'A+': 'bg-emerald-100 text-emerald-800',
    'A': 'bg-green-100 text-green-800',
    'A-': 'bg-blue-100 text-blue-800',
    'B+': 'bg-cyan-100 text-cyan-800',
    'B': 'bg-indigo-100 text-indigo-800',
    'B-': 'bg-purple-100 text-purple-800',
    'C+': 'bg-yellow-100 text-yellow-800',
    'C': 'bg-orange-100 text-orange-800',
    'D': 'bg-red-100 text-red-800',
    'F': 'bg-red-200 text-red-900',
  }
  return gradeColors[grade] || 'bg-gray-100 text-gray-800'
}

export const getFeeStatusColor = (status) => {
  const statusColors = {
    'PAID': 'bg-green-100 text-green-800',
    'UNPAID': 'bg-red-100 text-red-800',
    'PARTIAL': 'bg-yellow-100 text-yellow-800',
  }
  return statusColors[status] || 'bg-gray-100 text-gray-800'
}
