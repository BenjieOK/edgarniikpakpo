import { NavLink } from 'react-router-dom'
import MaterialIcon from '../MaterialIcon/MaterialIcon'
import styles from './BottomNav.module.css'

const NAV_LINKS = [
  { to: '/', label: 'Home', end: true, icon: 'home' },
  { to: '/about', label: 'About', icon: 'person' },
  { to: '/portfolio', label: 'Portfolio', icon: 'work' },
  { to: '/blog', label: 'Blog', icon: 'article' },
  { to: '/contact', label: 'Contact', icon: 'mail' },
]

export default function BottomNav() {
  return (
    <nav className={styles.bottomNav} aria-label="Primary">
      {NAV_LINKS.map((link) => (
        <NavLink
          key={link.to}
          to={link.to}
          end={link.end}
          className={({ isActive }) =>
            isActive ? `${styles.item} ${styles.active}` : styles.item
          }
        >
          <MaterialIcon name={link.icon} className={styles.icon} />
          <span className={styles.label}>{link.label}</span>
        </NavLink>
      ))}
    </nav>
  )
}
