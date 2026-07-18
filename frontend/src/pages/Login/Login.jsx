import { useEffect, useState } from 'react'
import { api } from '../../api/client'
import MaterialIcon from '../../components/MaterialIcon/MaterialIcon'
import styles from './Login.module.css'

const EMPTY_FORM = { username: '', password: '' }

export default function Login() {
  const [form, setForm] = useState(EMPTY_FORM)
  const [status, setStatus] = useState('idle') // idle | sending | error
  const [error, setError] = useState(null)

  useEffect(() => {
    api.primeCsrf().catch(() => {})
  }, [])

  const handleChange = (e) => {
    setForm((prev) => ({ ...prev, [e.target.name]: e.target.value }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setStatus('sending')
    setError(null)
    try {
      const res = await api.login(form.username, form.password)
      window.location.href = res.redirect || '/admin/'
    } catch (err) {
      setStatus('error')
      setError(err.message)
    }
  }

  return (
    <div className={styles.wrap}>
      <div className={`container ${styles.container}`}>
        <div className={styles.card}>
          <span className={styles.icon}>
            <MaterialIcon name="lock" />
          </span>
          <h1 className={styles.title}>Login</h1>
          <p className={styles.subtitle}>Sign in here.</p>

          <form className={styles.form} onSubmit={handleSubmit}>
            <label>
              Username
              <input
                type="text"
                name="username"
                value={form.username}
                onChange={handleChange}
                autoComplete="username"
                autoFocus
                required
              />
            </label>
            <label>
              Password
              <input
                type="password"
                name="password"
                value={form.password}
                onChange={handleChange}
                autoComplete="current-password"
                required
              />
            </label>

            {status === 'error' && <p className={styles.errorText}>{error}</p>}

            <button type="submit" className="btn btn-primary" disabled={status === 'sending'}>
              {status === 'sending' ? 'Signing in…' : 'Sign In'}
            </button>
          </form>
        </div>
      </div>
    </div>
  )
}
