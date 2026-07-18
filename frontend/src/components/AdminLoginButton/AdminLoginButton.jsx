import { Link } from 'react-router-dom'
import MaterialIcon from '../MaterialIcon/MaterialIcon'
import styles from './AdminLoginButton.module.css'

export default function AdminLoginButton() {
  return (
    <Link to="/login" className={styles.button} aria-label="Admin Login" title="Admin Login">
      <MaterialIcon name="lock" />
    </Link>
  )
}
