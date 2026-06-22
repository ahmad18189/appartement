import { computed, watch } from "vue";
import { useHead } from "@vueuse/head";
import { useAppartmentStore } from "@/stores/Store";
import { useLanguageStore } from "@/stores/languageStore";

const LEGACY_KEYWORD_FIELDS = {
  home: "home_keyword",
  about_us: "about_us_keywords",
  contact: "contact_us_keywords",
  projects: "projects_keywords",
  properties: "property_keywords",
  blog: "media_center_keywords",
  faq: "faq_keywords",
};

const LEGACY_DESCRIPTION_FIELDS = {
  home: "home_description",
  about_us: "about_us_description",
  contact: "contact_us_description",
  projects: "projects_description",
  properties: "properties_description",
  blog: "blog_description",
  faq: "faq_description",
};

export function usePageSeo(pageKey, fallbackTitle = "") {
  const store = useAppartmentStore();
  const languageStore = useLanguageStore();
  const isArabic = computed(() => languageStore.isArabic);

  const pageSeo = computed(() => {
    const pages = store.settings?.website_seo_pages || [];
    return pages.find((page) => page.page_key === pageKey) || {};
  });

  const applySeo = () => {
    const seo = pageSeo.value;
    const settings = store.settings || {};
    const suffix = isArabic.value ? "__ar_" : "__en_";
    const siteName = isArabic.value
      ? settings.website_name__ar_
      : settings.website_name__en_;

    const metaTitle =
      seo[`meta_title${suffix}`] ||
      settings[`${LEGACY_KEYWORD_FIELDS[pageKey] || "home_keyword"}${suffix}`] ||
      fallbackTitle;

    const description =
      seo[`meta_description${suffix}`] ||
      settings[`${LEGACY_DESCRIPTION_FIELDS[pageKey] || "home_description"}${suffix}`] ||
      "";

    const keywords =
      seo[`focus_keyword${suffix}`] ||
      settings[`${LEGACY_KEYWORD_FIELDS[pageKey] || "home_keyword"}${suffix}`] ||
      "";

    const ogTitle = seo[`og_title${suffix}`] || metaTitle;
    const ogDescription = seo[`og_description${suffix}`] || description;
    const ogImage = seo.og_image ? store.imageFormat(seo.og_image) : "";
    const canonical = seo.canonical_url || "";
    const robots = seo.robots === "Noindex" ? "noindex, nofollow" : "index, follow";

    useHead({
      title: siteName && metaTitle ? `${siteName} - ${metaTitle}` : metaTitle || siteName,
      meta: [
        { name: "description", content: description },
        { name: "keywords", content: keywords },
        { name: "robots", content: robots },
        { property: "og:title", content: ogTitle },
        { property: "og:description", content: ogDescription },
        ...(ogImage ? [{ property: "og:image", content: ogImage }] : []),
      ],
      link: canonical ? [{ rel: "canonical", href: canonical }] : [],
      script: seo.schema_markup
        ? [
            {
              type: "application/ld+json",
              children: seo.schema_markup,
            },
          ]
        : [],
    });
  };

  watch([pageSeo, isArabic, () => store.settings], applySeo, { immediate: true, deep: true });

  return { pageSeo, isArabic };
}

export function buildArticleSeo(blog, settings, store, isArabic) {
  const suffix = isArabic ? "__ar_" : "__en_";
  const siteName = isArabic ? settings.website_name__ar_ : settings.website_name__en_;
  const metaTitle = blog[`meta_title${suffix}`] || blog[`title${suffix}`];
  const description =
    blog[`meta_description${suffix}`] ||
    blog[`excerpt${suffix}`] ||
    settings[`blog_description${suffix}`] ||
    "";
  const keywords =
    blog[`focus_keyword${suffix}`] ||
    settings[`media_center_keywords${suffix}`] ||
    "";
  const h1 = blog[`h1${suffix}`] || blog[`title${suffix}`];
  const ogTitle = blog[`og_title${suffix}`] || metaTitle;
  const ogDescription = blog[`og_description${suffix}`] || description;
  const ogImage = blog.og_image
    ? store.imageFormat(blog.og_image)
    : blog.thumbnail
      ? store.imageFormat(blog.thumbnail)
      : "";
  const canonical =
    blog.canonical_url ||
    `${window.location.origin}/blog/${isArabic ? blog.slug__ar_ || blog.slug__en_ : blog.slug__en_ || blog.slug__ar_}`;
  const robots = blog.robots === "Noindex" ? "noindex, nofollow" : "index, follow";

  return {
    title: siteName ? `${siteName} - ${metaTitle}` : metaTitle,
    meta: [
      { name: "description", content: description },
      { name: "keywords", content: keywords },
      { name: "robots", content: robots },
      { property: "og:title", content: ogTitle },
      { property: "og:description", content: ogDescription },
      ...(ogImage ? [{ property: "og:image", content: ogImage }] : []),
      { property: "og:type", content: "article" },
    ],
    link: [{ rel: "canonical", href: canonical }],
    script: blog.schema_markup
      ? [{ type: "application/ld+json", children: blog.schema_markup }]
      : [],
    h1,
  };
}
