import { useEffect, useState } from 'react'
import { api } from '../../api/client'
import { splitParagraphs } from '../../utils/text'
import PageHeader from '../../components/PageHeader/PageHeader'
import QuoteBanner from '../../components/QuoteBanner/QuoteBanner'
import Loader from '../../components/Loader/Loader'
import ErrorMessage from '../../components/ErrorMessage/ErrorMessage'
import styles from './About.module.css'

export default function About() {
  const [about, setAbout] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    let cancelled = false
    api
      .getAbout()
      .then((data) => {
        if (!cancelled) setAbout(data)
      })
      .catch((err) => {
        if (!cancelled) setError(err.message)
      })
      .finally(() => {
        if (!cancelled) setLoading(false)
      })
    return () => {
      cancelled = true
    }
  }, [])

  if (loading) return <Loader label="Loading about page…" />
  if (error) return <ErrorMessage message={error} />
  if (!about) return null

  return (
    <div>
      <PageHeader eyebrow={about.eyebrow} title={about.heading} subtitle={about.intro} />
      <QuoteBanner quote={about.quote} />

      <section className="section">
        <div className={`container ${styles.layout}`}>
          <aside className={styles.sidebar}>
            {about.profile_image && (
              <div className={styles.imageWrap}>
                <img src={about.profile_image} alt={about.heading} />
              </div>
            )}
            {about.resume && (
              <a href={about.resume} className="btn btn-solid" download>
                Download Resume
              </a>
            )}
          </aside>

          <div className={styles.sections}>
            {about.sections.map((section) => (
              <article key={section.id} className={styles.section}>
                <h2 className={styles.sectionHeading}>{section.heading}</h2>
                {splitParagraphs(section.body).map((paragraph, i) => (
                  <p key={i} className={styles.paragraph}>
                    {paragraph}
                  </p>
                ))}
              </article>
            ))}
          </div>
        </div>
      </section>
    </div>
  )
}
