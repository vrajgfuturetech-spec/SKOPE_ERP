import { useState, useEffect } from 'react'
import { CyberButton } from './NextGenUI'

interface TemplateFormProps {
  template?: any
  onSave: (data: any) => void
  onCancel: () => void
}

export default function TemplateForm({ template, onSave, onCancel }: TemplateFormProps) {
  const [formData, setFormData] = useState({
    name: '',
    type: 'email' as 'email' | 'sms' | 'whatsapp',
    subject: '',
    content: '',
    preview_url: ''
  })

  useEffect(() => {
    if (template) {
      setFormData({
        name: template.name || '',
        type: template.type || 'email',
        subject: template.subject || '',
        content: template.content || '',
        preview_url: template.preview_url || ''
      })
    }
  }, [template])

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    onSave(formData)
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div>
        <label className="block text-sm font-medium text-gray-300 mb-2">
          Template Name
        </label>
        <input
          type="text"
          value={formData.name}
          onChange={(e) => setFormData({ ...formData, name: e.target.value })}
          className="w-full px-4 py-3 rounded-xl bg-white/[0.03] border border-white/10 text-white placeholder-gray-500 focus:border-purple-500 focus:ring-2 focus:ring-purple-500/20 transition-all"
          placeholder="Enter template name"
          required
        />
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-300 mb-2">
          Type
        </label>
        <select
          value={formData.type}
          onChange={(e) => setFormData({ ...formData, type: e.target.value as any })}
          className="w-full px-4 py-3 rounded-xl bg-white/[0.03] border border-white/10 text-white focus:border-purple-500 focus:ring-2 focus:ring-purple-500/20 transition-all"
          required
        >
          <option value="email">Email</option>
          <option value="sms">SMS</option>
          <option value="whatsapp">WhatsApp</option>
        </select>
      </div>

      {formData.type === 'email' && (
        <div>
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Subject
          </label>
          <input
            type="text"
            value={formData.subject}
            onChange={(e) => setFormData({ ...formData, subject: e.target.value })}
            className="w-full px-4 py-3 rounded-xl bg-white/[0.03] border border-white/10 text-white placeholder-gray-500 focus:border-purple-500 focus:ring-2 focus:ring-purple-500/20 transition-all"
            placeholder="Email subject"
          />
        </div>
      )}

      <div>
        <label className="block text-sm font-medium text-gray-300 mb-2">
          Content
        </label>
        <textarea
          value={formData.content}
          onChange={(e) => setFormData({ ...formData, content: e.target.value })}
          className="w-full px-4 py-3 rounded-xl bg-white/[0.03] border border-white/10 text-white placeholder-gray-500 focus:border-purple-500 focus:ring-2 focus:ring-purple-500/20 transition-all min-h-[150px]"
          placeholder="Template content (use {customer_name}, {store_name}, etc. for variables)"
          required
        />
        <p className="text-xs text-gray-500 mt-1">
          Available variables: {'{customer_name}'}, {'{store_name}'}, {'{discount}'}, {'{code}'}
        </p>
      </div>

      <div className="flex gap-3 pt-4">
        <CyberButton
          type="button"
          variant="secondary"
          onClick={onCancel}
          className="flex-1"
        >
          Cancel
        </CyberButton>
        <CyberButton
          type="submit"
          variant="primary"
          className="flex-1"
        >
          {template ? 'Update Template' : 'Create Template'}
        </CyberButton>
      </div>
    </form>
  )
}
