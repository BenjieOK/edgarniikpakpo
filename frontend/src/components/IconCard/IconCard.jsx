import MaterialIcon from '../MaterialIcon/MaterialIcon'
import styles from './IconCard.module.css'

export default function IconCard({ icon, title, description }) {
  return (
    <article className={styles.card}>
      <div className={styles.iconWrap}>
        <MaterialIcon name={icon} className={styles.icon} />
      </div>
      <h3 className={styles.title}>{title}</h3>
      <p className={styles.description}>{description}</p>
    </article>
  )
}
