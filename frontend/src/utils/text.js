export function splitParagraphs(text) {
  if (!text) return []
  return text.split(/\n\s*\n/).map((p) => p.trim()).filter(Boolean)
}
