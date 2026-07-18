const API_BASE = '/api'

function getCsrfToken() {
  const match = document.cookie.match(/(?:^|; )csrftoken=([^;]*)/)
  return match ? decodeURIComponent(match[1]) : null
}

async function request(path, options = {}) {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: { 'Content-Type': 'application/json', ...(options.headers || {}) },
    ...options,
  })

  if (!res.ok) {
    const data = await res.json().catch(() => null)
    const message =
      (data && (data.detail || Object.values(data)[0])) ||
      `Request failed with status ${res.status}`
    throw new Error(Array.isArray(message) ? message[0] : message)
  }

  if (res.status === 204) return null
  return res.json()
}

export const api = {
  getSiteSettings: () => request('/site-settings/'),
  getHeroSlides: () => request('/hero-slides/'),
  getExpertiseAreas: () => request('/expertise-areas/'),
  getAbout: () => request('/about/'),
  getPortfolioPage: () => request('/portfolio/'),
  getHighlights: () => request('/portfolio/highlights/'),
  getProjects: () => request('/portfolio/projects/'),
  getEducation: () => request('/portfolio/education/'),
  getCategories: () => request('/blog/categories/'),
  getPosts: (categorySlug) =>
    request(categorySlug ? `/blog/?category=${encodeURIComponent(categorySlug)}` : '/blog/'),
  getPost: (slug) => request(`/blog/${slug}/`),
  sendContactMessage: (payload) =>
    request('/contact/', { method: 'POST', body: JSON.stringify(payload) }),
  primeCsrf: () => request('/auth/csrf/'),
  login: (username, password) =>
    request('/auth/login/', {
      method: 'POST',
      headers: { 'X-CSRFToken': getCsrfToken() },
      body: JSON.stringify({ username, password }),
    }),
}
