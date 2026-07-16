import { Link } from 'react-router-dom'
import MaterialIcon from '../MaterialIcon/MaterialIcon'
import styles from './BlogCard.module.css'

const dateFormatter = new Intl.DateTimeFormat('en-US', {
  year: 'numeric',
  month: 'long',
  day: 'numeric',
})

export default function BlogCard({ post }) {
  return (
    <article className={`${styles.card} ${post.featured ? styles.featured : ''}`}>
      {post.cover_image && (
        <Link to={`/blog/${post.slug}`} className={styles.imageWrap}>
          <img src={post.cover_image} alt={post.title} />
          {post.featured && <span className={styles.featuredBadge}>Featured</span>}
        </Link>
      )}
      <div className={styles.body}>
        <span className={styles.meta}>
          {post.category && <span className="badge">{post.category.name}</span>}
          <span className={styles.date}>
            {dateFormatter.format(new Date(post.published_at))}
          </span>
        </span>
        <h3 className={styles.title}>
          <Link to={`/blog/${post.slug}`}>{post.title}</Link>
        </h3>
        {post.excerpt && <p className={styles.excerpt}>{post.excerpt}</p>}
        <Link to={`/blog/${post.slug}`} className={styles.readMore}>
          Read more <MaterialIcon name="arrow_forward" />
        </Link>
      </div>
    </article>
  )
}
