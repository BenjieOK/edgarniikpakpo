import { useCallback, useEffect, useRef, useState } from 'react'
import SmartLink from '../SmartLink/SmartLink'
import MaterialIcon from '../MaterialIcon/MaterialIcon'
import styles from './HeroSlider.module.css'

const AUTO_ADVANCE_MS = 7000

export default function HeroSlider({ slides }) {
  const [index, setIndex] = useState(0)
  const [paused, setPaused] = useState(false)
  const timerRef = useRef(null)

  const goTo = useCallback(
    (i) => {
      if (!slides.length) return
      setIndex(((i % slides.length) + slides.length) % slides.length)
    },
    [slides.length],
  )

  const next = useCallback(() => goTo(index + 1), [goTo, index])
  const prev = useCallback(() => goTo(index - 1), [goTo, index])

  useEffect(() => {
    if (paused || slides.length < 2) return undefined
    timerRef.current = setInterval(next, AUTO_ADVANCE_MS)
    return () => clearInterval(timerRef.current)
  }, [next, paused, slides.length])

  if (!slides.length) return null

  return (
    <section
      className={styles.hero}
      onMouseEnter={() => setPaused(true)}
      onMouseLeave={() => setPaused(false)}
    >
      {slides.map((slide, i) => (
        <div
          key={slide.id}
          className={`${styles.slide} ${i === index ? styles.active : ''}`}
          aria-hidden={i !== index}
        >
          <div
            className={styles.slideImage}
            style={{ backgroundImage: `url(${slide.image})` }}
          />
          <div className={styles.content}>
            <span className={styles.kicker}>Edgar Nii Kpakpo Addo</span>
            <h1 className={styles.title}>{slide.title}</h1>
            {slide.description && <p className={styles.description}>{slide.description}</p>}
            {slide.button_text && (
              <SmartLink to={slide.button_link} className={`btn btn-primary ${styles.button}`}>
                {slide.button_text}
                <MaterialIcon name="arrow_forward" />
              </SmartLink>
            )}
          </div>
        </div>
      ))}

      {slides.length > 1 && (
        <>
          <button className={`${styles.arrow} ${styles.prev}`} onClick={prev} aria-label="Previous slide">
            <MaterialIcon name="chevron_left" />
          </button>
          <button className={`${styles.arrow} ${styles.next}`} onClick={next} aria-label="Next slide">
            <MaterialIcon name="chevron_right" />
          </button>

          <div className={styles.dots}>
            {slides.map((slide, i) => (
              <button
                key={slide.id}
                className={i === index ? `${styles.dot} ${styles.dotActive}` : styles.dot}
                onClick={() => goTo(i)}
                aria-label={`Go to slide ${i + 1}`}
              />
            ))}
          </div>

          <div className={styles.counter}>
            <span className={styles.counterActive}>{String(index + 1).padStart(2, '0')}</span>
            <span className={styles.counterDivider} />
            <span>{String(slides.length).padStart(2, '0')}</span>
          </div>
        </>
      )}
    </section>
  )
}
