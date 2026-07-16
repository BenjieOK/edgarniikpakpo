export default function MaterialIcon({ name, className = '', ...rest }) {
  return (
    <span className={`material-symbols-rounded ${className}`} aria-hidden="true" {...rest}>
      {name}
    </span>
  )
}
