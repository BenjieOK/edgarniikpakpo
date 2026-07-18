import { useState } from 'react'
import { api } from '../../api/client'
import { useSiteSettings } from '../../context/SiteSettingsContext'
import { SOCIAL_LINKS } from '../../components/SocialIcons/socialLinks'
import PageHeader from '../../components/PageHeader/PageHeader'
import MaterialIcon from '../../components/MaterialIcon/MaterialIcon'
import styles from './Contact.module.css'

const EMPTY_FORM = { first_name: '', last_name: '', phone: '', email: '', message: '' }

export default function Contact() {
  const { settings } = useSiteSettings()
  const [form, setForm] = useState(EMPTY_FORM)
  const [status, setStatus] = useState('idle') // idle | sending | sent | error
  const [error, setError] = useState(null)

  const activeSocials = SOCIAL_LINKS.filter((s) => settings?.[s.key])

  const handleChange = (e) => {
    setForm((prev) => ({ ...prev, [e.target.name]: e.target.value }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setStatus('sending')
    setError(null)
    try {
      await api.sendContactMessage(form)
      setStatus('sent')
      setForm(EMPTY_FORM)
    } catch (err) {
      setStatus('error')
      setError(err.message)
    }
  }

  return (
    <div>
      <PageHeader eyebrow="Contact" title="Get In Touch" />

      <section className="section">
        <div className={`container ${styles.layout}`}>
          <div className={styles.formCol}>
            <h2 className={styles.formHeading}>Send a Message</h2>
            <p className={styles.formIntro}>
              For collaborations, consulting, or speaking engagements, please reach out.
            </p>

            <form className={styles.form} onSubmit={handleSubmit}>
              <div className={styles.row}>
                <label>
                  <span>
                    First Name <p className={styles.required}>*</p> 
                  </span>
                  <input
                    type="text"
                    name="first_name"
                    value={form.first_name}
                    onChange={handleChange}
                    required
                  />
                </label>
                <label>
                  <span>
                     Last Name <p className={styles.required}>*</p>
                  </span>
                  <input
                    type="text"
                    name="last_name"
                    value={form.last_name}
                    onChange={handleChange}
                    required
                  />
                </label>
              </div>
              <div className={styles.row}>
                <label>
                  <span>
                     Email <p className={styles.required}>*</p>
                  </span>
                  <input
                    type="email"
                    name="email"
                    value={form.email}
                    onChange={handleChange}
                    required
                  />
                </label>
                <label>
                  Phone Number <p className={styles.optional}>(optional)</p>
                  <input type="tel" name="phone" value={form.phone} onChange={handleChange} />
                </label>
              </div>
              <label>
                <span>
                  Message <p className={styles.required}>*</p>
                </span>
                <textarea
                  name="message"
                  rows={6}
                  value={form.message}
                  onChange={handleChange}
                  required
                />
              </label>

              <button type="submit" className="btn btn-primary" disabled={status === 'sending'}>
                {status === 'sending' ? 'Sending…' : 'Send Message'}
              </button>

              {status === 'sent' && (
                <p className={styles.success}>
                  <MaterialIcon name="check_circle" /> Thanks! Your message has been sent.
                </p>
              )}
              {status === 'error' && <p className={styles.errorText}>{error}</p>}
            </form>
          </div>

          <aside className={styles.infoCol}>
            <h3 className={styles.infoHeading}>Contact Information</h3>

            {settings?.address && (
              <div className={styles.infoRow}>
                <MaterialIcon name="location_on" className={styles.infoIcon} />
                <span>{settings.address}</span>
              </div>
            )}
            {settings?.email && (
              <div className={styles.infoRow}>
                <MaterialIcon name="mail" className={styles.infoIcon} />
                <a href={`mailto:${settings.email}`}>{settings.email}</a>
              </div>
            )}

            {activeSocials.length > 0 && (
              <>
                <h4 className={styles.socialHeading}>Connect on Social Media</h4>
                <ul className={styles.socials}>
                  {activeSocials.map((s) => (
                    <li key={s.key}>
                      <a href={settings[s.key]} target="_blank" rel="noreferrer" aria-label={s.label}>
                        {s.icon}
                      </a>
                    </li>
                  ))}
                </ul>
              </>
            )}
          </aside>
        </div>
      </section>
    </div>
  )
}
