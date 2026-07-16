import { Link } from 'react-router-dom'

// Renders an internal <Link> for app-relative paths and a plain <a> for
// external URLs, so admin-editable link fields (hero buttons, project links)
// work no matter which kind of value an editor enters.
export default function SmartLink({ to, children, ...rest }) {
  const isExternal = /^https?:\/\//i.test(to || '')

  if (!to || isExternal) {
    return (
      <a href={to || '#'} target={isExternal ? '_blank' : undefined} rel="noreferrer" {...rest}>
        {children}
      </a>
    )
  }

  return (
    <Link to={to} {...rest}>
      {children}
    </Link>
  )
}
