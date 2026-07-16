import { useEffect, useState } from 'react'
import { api } from '../../api/client'
import PageHeader from '../../components/PageHeader/PageHeader'
import IconCard from '../../components/IconCard/IconCard'
import MaterialIcon from '../../components/MaterialIcon/MaterialIcon'
import Loader from '../../components/Loader/Loader'
import ErrorMessage from '../../components/ErrorMessage/ErrorMessage'
import styles from './Portfolio.module.css'

export default function Portfolio() {
  const [page, setPage] = useState(null)
  const [highlights, setHighlights] = useState([])
  const [projects, setProjects] = useState([])
  const [education, setEducation] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    let cancelled = false
    Promise.all([
      api.getPortfolioPage(),
      api.getHighlights(),
      api.getProjects(),
      api.getEducation(),
    ])
      .then(([pageData, highlightData, projectData, educationData]) => {
        if (cancelled) return
        setPage(pageData)
        setHighlights(highlightData)
        setProjects(projectData)
        setEducation(educationData)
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

  if (loading) return <Loader label="Loading portfolio…" />
  if (error) return <ErrorMessage message={error} />
  if (!page) return null

  const hasPublications = page.publications_text || page.memberships_text

  return (
    <div>
      <PageHeader eyebrow={page.eyebrow} title={page.heading} subtitle={page.subtitle} />

      {highlights.length > 0 && (
        <section className="section">
          <div className="container">
            <div className={styles.highlightGrid}>
              {highlights.map((h) => (
                <IconCard key={h.id} icon={h.icon} title={h.title} description={h.description} />
              ))}
            </div>
          </div>
        </section>
      )}

      {(page.experience_intro || projects.length > 0) && (
        <section className="section section-alt">
          <div className="container">
            <div className="section-header">
              <span className="section-eyebrow">Experience</span>
              <h2>Professional Experience & Signature Projects</h2>
              {page.experience_intro && <p>{page.experience_intro}</p>}
            </div>

            {projects.length > 0 && (
              <div className={styles.projectList}>
                {projects.map((project) => (
                  <article key={project.id} className={styles.projectCard}>
                    <div className={styles.projectHeader}>
                      <h3 className={styles.projectTitle}>{project.title}</h3>
                      <span
                        className={
                          project.status === 'completed' ? 'badge' : 'badge badge-accent'
                        }
                      >
                        {project.status_display}
                      </span>
                    </div>
                    <p className={styles.projectDescription}>{project.description}</p>
                  </article>
                ))}
              </div>
            )}
          </div>
        </section>
      )}

      {education.length > 0 && (
        <section className="section">
          <div className="container">
            <div className="section-header">
              <span className="section-eyebrow">Academic Journey</span>
              <h2>Education</h2>
            </div>

            <div className={styles.timeline}>
              {education.map((edu) => (
                <div key={edu.id} className={styles.timelineItem}>
                  <div className={styles.timelineMarker} />
                  <div className={styles.timelineContent}>
                    <h3 className={styles.timelineDegree}>{edu.degree}</h3>
                    <p className={styles.timelineInstitution}>{edu.institution}</p>
                    {edu.details && <p className={styles.timelineDetails}>{edu.details}</p>}
                  </div>
                </div>
              ))}
            </div>
          </div>
        </section>
      )}

      {hasPublications && (
        <section className="section section-alt">
          <div className={`container ${styles.pubGrid}`}>
            {page.publications_text && (
              <div className={styles.pubCard}>
                <MaterialIcon name="menu_book" className={styles.pubIcon} />
                <h3>Academic Publications</h3>
                <p>{page.publications_text}</p>
                {page.publications_link && (
                  <a
                    href={page.publications_link}
                    target="_blank"
                    rel="noreferrer"
                    className={styles.pubLink}
                  >
                    {page.publications_link_text || 'View Publications'}
                    <MaterialIcon name="arrow_outward" />
                  </a>
                )}
              </div>
            )}
            {page.memberships_text && (
              <div className={styles.pubCard}>
                <MaterialIcon name="groups" className={styles.pubIcon} />
                <h3>Professional Memberships</h3>
                <p>{page.memberships_text}</p>
              </div>
            )}
          </div>
        </section>
      )}
    </div>
  )
}
