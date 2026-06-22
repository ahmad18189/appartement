<template>
  <div class="blog-page" id="main-wrapper">
    <NavbarDark />

    <section
      class="image-cover faq-sec text-center"
      :style="{
        background: `#eff6ff url(${state.bg}) no-repeat`,
        backgroundSize: 'cover',
      }"
    >
      <div class="container py-2">
        <div class="row">
          <div
            class="col-lg-12 col-md-12 position-relative z-1 faq-title-container"
          >
            <h2
              class="ipt-title mb-3"
              style="color: white !important; font-size: 2.5rem"
            >
              {{ t("blog_detail_title") }}
            </h2>
            <span
              class="ipn-subtitle"
              style="color: white !important; font-size: 1.25rem"
              >{{ t("blog_detail_subtitle") }}</span
            >
          </div>
        </div>
      </div>
    </section>
    <section class="gray-simple">
      <div class="container">
        <div class="row">
          <div class="col-lg-8 col-md-12 col-sm-12 col-12">
            <div
              class="blog-details single-post-item format-standard shadow rounded-4"
            >
              <div class="post-details">
                <div class="post-featured-img">
                  <Skeleton
                    v-if="state.loader && !state.blogInfo?.thumbnail"
                    width="full"
                    height="20rem"
                  ></Skeleton>
                  <img
                    v-if="!state.loader && state.blogInfo?.thumbnail"
                    class="img-fluid rounded-2 fixed-height"
                    :src="
                      appartmentStore.imageFormat(state.blogInfo?.thumbnail)
                    "
                    :alt="thumbnailAlt"
                  />
                </div>
                <div v-if="state.loader">
                  <Skeleton
                    :key="index"
                    v-for="(item, index) in skeletonRange"
                    class="mb-3"
                    width="full"
                  ></Skeleton>
                </div>

                <div v-if="!state.loader" class="blog-body p-4">
                  <div class="post-top-meta mb-3">
                    <span
                      style="color: white !important"
                      class="post-date label bg-seegreen text-light"
                      ><i class="ti ti-calendar me-2"></i
                      >{{ state.blogInfo.created_at }}</span
                    >
                  </div>
                  <h1 class="bl-title article-h1">
                    {{ articleH1 }}
                  </h1>
                  <div
                    v-html="articleContent"
                    class="article-content text-dark my-3"
                  ></div>
                </div>
              </div>
            </div>
          </div>
          <div class="col-lg-4 col-md-12 col-sm-12 col-12">
            <BlogSidebar @navigate="navigate" />
          </div>
        </div>
      </div>
    </section>

    <FooterTop :bg="'theme-bg'" />

    <FooterDark />

    <ScrollToTop />
  </div>
</template>

<script setup>
import { useRoute } from "vue-router";
import BlogSidebar from "@/components/blog-sidebar.vue";
import FooterDark from "@/components/footer/footer-dark.vue";
import FooterTop from "@/components/footer/footer-top.vue";
import NavbarDark from "@/components/navbar/navbar-dark.vue";
import ScrollToTop from "@/components/scroll-to-top.vue";
import { useToast } from "primevue/usetoast";
import { onMounted, reactive, computed, watch } from "vue";
import { useAppartmentStore } from "@/stores/Store";
import { useI18n } from "vue-i18n";
import { useLanguageStore } from "@/stores/languageStore";
import { useHead } from "@vueuse/head";
import { buildArticleSeo } from "@/composables/usePageSeo";

const { t } = useI18n();
const toast = useToast();

const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();

const skeletonRange = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
const route = useRoute();

const state = reactive({
  loader: false,
  blogInfo: {},
  isArabic: computed(() => languageStore.isArabic),
  languageChanged: computed(() => languageStore.languageChanged),
  bg: localStorage.getItem("cachedBg") || "",
  settings: computed(() => appartmentStore.settings || {}),
});

const blogIdentifier = computed(() => route.params.slug || route.params.id);

const articleH1 = computed(() => {
  if (!state.blogInfo || !Object.keys(state.blogInfo).length) return "";
  const suffix = state.isArabic ? "__ar_" : "__en_";
  return (
    state.blogInfo[`h1${suffix}`] || state.blogInfo[`title${suffix}`] || ""
  );
});

const articleContent = computed(() => {
  if (!state.blogInfo) return "";
  return state.isArabic
    ? state.blogInfo.content__ar_
    : state.blogInfo.content__en_;
});

const thumbnailAlt = computed(() => {
  if (!state.blogInfo) return "blog image";
  const suffix = state.isArabic ? "__ar_" : "__en_";
  return (
    state.blogInfo[`thumbnail_alt${suffix}`] ||
    state.blogInfo[`title${suffix}`] ||
    "blog image"
  );
});

const updateHead = () => {
  if (!state.blogInfo || Object.keys(state.blogInfo).length === 0) return;
  const seo = buildArticleSeo(
    state.blogInfo,
    state.settings,
    appartmentStore,
    state.isArabic
  );
  useHead({
    title: seo.title,
    meta: seo.meta,
    link: seo.link,
    script: seo.script,
  });
};

const getBlogByName = async (blogName) => {
  state.loader = true;
  state.blogInfo = {};
  appartmentStore.getBlogByName(blogName).subscribe(
    async (response) => {
      state.blogInfo = response.data.message.data.blog;
      updateHead();
      state.loader = false;
    },
    () => {
      toast.add({
        severity: "error",
        summary: "Blog info error",
        detail: "Failed to get blog info!",
        life: 3000,
      });
      state.loader = false;
    }
  );
};

watch(
  () => state.blogInfo,
  () => {
    if (Object.keys(state.blogInfo).length > 0) {
      updateHead();
    }
  }
);

watch(
  () => state.isArabic,
  () => {
    if (Object.keys(state.blogInfo).length > 0) {
      updateHead();
    }
  }
);

watch(
  () => blogIdentifier.value,
  async (value) => {
    if (value) {
      window.scrollTo(0, 0);
      await getBlogByName(value);
    }
  }
);

const navigate = async (name) => {
  window.scrollTo(0, 0);
  await getBlogByName(name);
};

onMounted(async () => {
  if (state.settings && Object.keys(state.settings).length > 0) {
    const home_image = state?.settings?.home_image || "";
    state.bg = appartmentStore
      .imageFormat(home_image)
      .replaceAll(" ", "%20");
    const old_image = localStorage.getItem("cachedBg");
    if (old_image !== state.bg) {
      localStorage.setItem("cachedBg", state.bg);
    }
  } else {
    appartmentStore.getSettings().subscribe(
      async (response) => {
        const home_image = response?.data?.message?.data?.settings?.home_image || "";
        state.bg = appartmentStore
          .imageFormat(home_image)
          .replaceAll(" ", "%20");
        const old_image = localStorage.getItem("cachedBg");
        if (old_image !== state.bg) {
          localStorage.setItem("cachedBg", state.bg);
        }
      },
      () => {
        toast.add({
          severity: "error",
          summary: "Settings error",
          detail: "Failed to get background image!",
          life: 3000,
        });
      }
    );
  }
  await getBlogByName(blogIdentifier.value);
});
</script>

<style scoped>
.image-cover {
  position: relative;
  padding: 80px 0;
}

.image-cover .container {
  position: relative;
  z-index: 2;
}

.blog-details {
  background: #fff;
  border-radius: 8px;
  transition: all 0.3s ease;
}

.post-featured-img {
  position: relative;
  overflow: hidden;
  border-radius: 8px 8px 0 0;
}

.fixed-height {
  height: 400px;
  width: 100%;
  object-fit: cover;
}

.post-date {
  background-color: #bfa05d !important;
  padding: 0.4rem 1rem;
  border-radius: 4px;
  font-size: 0.9rem;
}

.article-h1,
.bl-title {
  margin: 0.5rem 0 1rem;
  font-size: 2rem;
  color: #333;
  line-height: 1.3;
}

.shadow {
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1) !important;
}

.article-content :deep(p) {
  margin-bottom: 1.25rem;
  line-height: 1.8;
  font-size: 1.05rem;
  color: #4e5c79;
}

.article-content :deep(h2),
.article-content :deep(h3),
.article-content :deep(h4) {
  margin: 1.5rem 0 0.75rem;
  color: #2c3e50;
  line-height: 1.4;
}

.article-content :deep(ul),
.article-content :deep(ol) {
  margin-bottom: 1.25rem;
  padding-inline-start: 1.5rem;
  line-height: 1.8;
}

.article-content :deep(img) {
  max-width: 100%;
  height: auto;
  border-radius: 8px;
  margin: 1.5rem 0;
}

.article-content :deep(iframe),
.article-content :deep(video) {
  width: 100%;
  aspect-ratio: 16 / 9;
  border: 0;
  border-radius: 8px;
  margin: 1.5rem 0;
}

.article-content :deep(a) {
  color: #bfa05d;
  font-weight: 600;
  text-decoration: underline;
}

.article-content :deep(a:hover) {
  color: #9a815a;
}

[dir="rtl"] .page-title-content {
  text-align: right;
}
</style>
