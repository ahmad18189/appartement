export function getBlogSlug(item, isArabic = false) {
  if (!item) return "";
  if (isArabic && item.slug__ar_) return item.slug__ar_;
  if (item.slug__en_) return item.slug__en_;
  if (item.slug__ar_) return item.slug__ar_;
  return item.name;
}

export function getBlogPath(item, isArabic = false) {
  const slug = getBlogSlug(item, isArabic);
  return slug ? `/blog/${slug}` : "/blog";
}
