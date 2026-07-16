import { useEffect, useState } from 'react'
import { api } from '../../api/client'
import PageHeader from '../../components/PageHeader/PageHeader'
import BlogCard from '../../components/BlogCard/BlogCard'
import Loader from '../../components/Loader/Loader'
import ErrorMessage from '../../components/ErrorMessage/ErrorMessage'
import styles from './Blog.module.css'

export default function Blog() {
  const [categories, setCategories] = useState([])
  const [activeCategory, setActiveCategory] = useState(null)
  const [posts, setPosts] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    let cancelled = false
    api
      .getCategories()
      .then((data) => {
        if (!cancelled) setCategories(data)
      })
      .catch(() => {})
    return () => {
      cancelled = true
    }
  }, [])

  useEffect(() => {
    let cancelled = false
    setLoading(true)
    api
      .getPosts(activeCategory)
      .then((data) => {
        if (!cancelled) setPosts(data.results || [])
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
  }, [activeCategory])

  return (
    <div>
      <PageHeader
        eyebrow="Blog"
        title="News & Insights"
        subtitle="Exploring topics in Maritime, Engineering, and Technical Education."
      />

      <section className="section">
        <div className="container">
          <div className={styles.tabs}>
            <button
              className={activeCategory === null ? `${styles.tab} ${styles.tabActive}` : styles.tab}
              onClick={() => setActiveCategory(null)}
            >
              All Posts
            </button>
            {categories.map((cat) => (
              <button
                key={cat.id}
                className={
                  activeCategory === cat.slug ? `${styles.tab} ${styles.tabActive}` : styles.tab
                }
                onClick={() => setActiveCategory(cat.slug)}
              >
                {cat.name}
              </button>
            ))}
          </div>

          {loading && <Loader label="Loading posts…" />}
          {error && <ErrorMessage message={error} />}
          {!loading && !error && posts.length === 0 && (
            <p className="text-muted">No posts published yet — check back soon.</p>
          )}
          {!loading && !error && posts.length > 0 && (
            <div className={styles.grid}>
              {posts.map((post) => (
                <BlogCard key={post.id} post={post} />
              ))}
            </div>
          )}
        </div>
      </section>
    </div>
  )
}
