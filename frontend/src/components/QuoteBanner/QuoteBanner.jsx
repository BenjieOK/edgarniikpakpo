import MaterialIcon from '../MaterialIcon/MaterialIcon'
import styles from './QuoteBanner.module.css'

export default function QuoteBanner({ quote }) {
  if (!quote) return null

  return (
    <section className={styles.banner}>
      <div className={`container ${styles.inner}`}>
        <MaterialIcon name="format_quote" className={styles.mark} />
        <blockquote className={styles.quote}>{quote}</blockquote>
      </div>
    </section>
  )
}
