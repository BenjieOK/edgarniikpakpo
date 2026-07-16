import { useEffect, useState } from 'react'
import { api } from '../../api/client'
import { useSiteSettings } from '../../context/SiteSettingsContext'
import { splitParagraphs } from '../../utils/text'
import HeroSlider from '../../components/HeroSlider/HeroSlider'
import IconCard from '../../components/IconCard/IconCard'
import SmartLink from '../../components/SmartLink/SmartLink'
import Loader from '../../components/Loader/Loader'
import ErrorMessage from '../../components/ErrorMessage/ErrorMessage'
import styles from './Home.module.css'

export default function Home() {
  const { settings } = useSiteSettings()
  const [slides, setSlides] = useState([])
  const [expertise, setExpertise] = useState([])
  const [about, setAbout] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    let cancelled = false

    Promise.all([api.getHeroSlides(), api.getExpertiseAreas(), api.getAbout()])
      .then(([slideData, expertiseData, aboutData]) => {
        if (cancelled) return
        setSlides(slideData)
        setExpertise(expertiseData)
        setAbout(aboutData)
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

  if (loading) return <Loader label="Loading…" />
  if (error) return <ErrorMessage message={error} />

  return (
    <div>
      <HeroSlider slides={slides} />

      {about && (
        <section className="section">
          <div className={`container ${styles.aboutLayout}`}>
            {about.profile_image && (
              <div className={styles.aboutImageWrap}>
                <img src={about.profile_image} alt={settings?.full_name} />
              </div>
            )}
            <div className={styles.aboutContent}>
              <span className="section-eyebrow">About</span>
              <h2 className={styles.aboutHeading}>{settings?.full_name || 'Edgar Nii Kpakpo Addo'}</h2>
              {splitParagraphs(about.home_teaser).map((paragraph, i) => (
                <p key={i} className={styles.aboutParagraph}>
                  {paragraph}
                </p>
              ))}
              <SmartLink to="/about" className="btn btn-solid">
                Read More
              </SmartLink>
            </div>
          </div>
        </section>
      )}

      {expertise.length > 0 && (
        <section className="section section-alt">
          <div className="container">
            <div className="section-header">
              <span className="section-eyebrow">What I Do</span>
              <h2>Areas of Expertise</h2>
            </div>
            <div className={styles.expertiseGrid}>
              {expertise.map((area) => (
                <IconCard
                  key={area.id}
                  icon={area.icon}
                  title={area.title}
                  description={area.description}
                />
              ))}
            </div>
          </div>
        </section>
      )}

      <section className={`section ${styles.cta}`}>
        <div className="container">
          <h2>{settings?.cta_heading || 'Join the Vision'}</h2>
          {settings?.cta_text && <p>{settings.cta_text}</p>}
          <SmartLink to={settings?.cta_button_link || '/contact'} className="btn btn-primary">
            {settings?.cta_button_text || 'Get In Touch'}
          </SmartLink>
        </div>
      </section>
    </div>
  )
}
