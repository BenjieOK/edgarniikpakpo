import { useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { api } from '../../api/client'
import MaterialIcon from '../../components/MaterialIcon/MaterialIcon'
import Loader from '../../components/Loader/Loader'
import ErrorMessage from '../../components/ErrorMessage/ErrorMessage'
import styles from './BlogPost.module.css'

const dateFormatter = new Intl.DateTimeFormat('en-US', {
  year: 'numeric',
  month: 'long',
  day: 'numeric',
})

export default function BlogPost() {
  const { slug } = useParams()
  const [post, setPost] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    let cancelled = false
    setLoading(true)
    setError(null)
    api
      .getPost(slug)
      .then((data) => {
        if (!cancelled) setPost(data)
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
  }, [slug])

  if (loading) return <Loader label="Loading post…" />
  if (error) return <ErrorMessage message={error} />
  if (!post) return null

  return (
    <article className={styles.post}>
      {post.cover_image && (
        <div className={styles.cover}>
          <img src={post.cover_image} alt={post.title} />
        </div>
      )}

      <div className={`container ${styles.container}`}>
        <Link to="/blog" className={styles.back}>
          <MaterialIcon name="arrow_back" /> Back to Blog
        </Link>
        <div className={styles.metaRow}>
          {post.category && <span className="badge">{post.category.name}</span>}
          <span className={styles.meta}>
            {dateFormatter.format(new Date(post.published_at))} · {post.author}
          </span>
        </div>
        <h1 className={styles.title}>{post.title}</h1>
        <div className={styles.content} dangerouslySetInnerHTML={{ __html: post.content }} />
      </div>
    </article>
  )
}
