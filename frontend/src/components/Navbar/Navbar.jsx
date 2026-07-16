import { useEffect, useState } from 'react'
import { NavLink, useLocation } from 'react-router-dom'
import { useSiteSettings } from '../../context/SiteSettingsContext'
import styles from './Navbar.module.css'

const NAV_LINKS = [
  { to: '/', label: 'Home', end: true },
  { to: '/about', label: 'About' },
  { to: '/portfolio', label: 'Portfolio' },
  { to: '/blog', label: 'Blog' },
  { to: '/contact', label: 'Contact' },
]

export default function Navbar() {
  const { settings } = useSiteSettings()
  const { pathname } = useLocation()
  const [scrolled, setScrolled] = useState(false)

  const isHome = pathname === '/'

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 40)
    onScroll()
    window.addEventListener('scroll', onScroll)
    return () => window.removeEventListener('scroll', onScroll)
  }, [])

  const transparent = isHome && !scrolled

  return (
    <header className={`${styles.navbar} ${transparent ? styles.transparent : styles.solid}`}>
      <div className={`container ${styles.inner}`}>
        <NavLink to="/" className={styles.brand}>
          {settings?.logo && <img src={settings.logo} alt="" className={styles.logo} />}
          {settings?.site_name || 'Edgar Nii Kpakpo'}
        </NavLink>

        <nav className={styles.links}>
          {NAV_LINKS.map((link) => (
            <NavLink
              key={link.to}
              to={link.to}
              end={link.end}
              className={({ isActive }) =>
                isActive ? `${styles.link} ${styles.active}` : styles.link
              }
            >
              {link.label}
            </NavLink>
          ))}
        </nav>
      </div>
    </header>
  )
}
