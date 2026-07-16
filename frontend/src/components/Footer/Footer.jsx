import { useSiteSettings } from '../../context/SiteSettingsContext'
import { SOCIAL_LINKS } from '../SocialIcons/socialLinks'
import styles from './Footer.module.css'

export default function Footer() {
  const { settings } = useSiteSettings()
  const year = new Date().getFullYear()
  const activeSocials = SOCIAL_LINKS.filter((s) => settings?.[s.key])

  return (
    <footer className={styles.footer}>
      <div className={`container ${styles.inner}`}>
        {activeSocials.length > 0 && (
          <ul className={styles.socials}>
            {activeSocials.map((s) => (
              <li key={s.key}>
                <a href={settings[s.key]} target="_blank" rel="noreferrer" aria-label={s.label}>
                  {s.icon}
                </a>
              </li>
            ))}
          </ul>
        )}

        <p className={styles.copyright}>
          © {year} {settings?.full_name || 'Edgar Nii Kpakpo Addo'}.{' '}
          {settings?.copyright_text || 'All Rights Reserved.'}
        </p>

        {settings?.address && <p className={styles.address}>{settings.address}</p>}
      </div>
    </footer>
  )
}
