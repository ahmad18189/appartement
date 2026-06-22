<template>
  <div id="main-wrapper">
    <NavbarDark />

    <section
      class="cover-one faq-sec text-center"
      :style="{
        background: `#eff6ff url(${bg}) no-repeat`,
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
              {{ t("blog_title") }}
            </h2>
            <span
              class="ipn-subtitle"
              style="color: white !important; font-size: 1.25rem"
              >{{ t("blog_subtitle") }}</span
            >
          </div>
        </div>
      </div>
    </section>

    <section class="gray-simple">
      <div class="container">
        <div class="row">
          <div class="col text-center">
            <div class="sec-heading center">
              <h2>{{ t("latest_news_title") }}</h2>
              <p>
                {{ t("latest_news_subtitle") }}
              </p>
            </div>
          </div>
        </div>

        <div v-if="state.loading" class="row justify-content-center g-4">
          <div
            class="col-xl-4 col-lg-4 col-md-6"
            :key="index"
            v-for="(item, index) in state.skeletonArray"
          >
            <div class="location-property-wrap rounded-4 p-2">
              <Skeleton width="full" height="20rem"></Skeleton>
            </div>
          </div>
        </div>
        <div
          v-if="!state.loading && state.blogData"
          class="row justify-content-center g-4"
        >
          <div
            v-for="(item, index) in state.blogData"
            :key="index"
            class="col-xl-4 col-lg-4 col-md-6"
          >
            <div class="blog-wrap-grid h-100 shadow">
              <div class="blog-thumb">
                <router-link :to="getBlogPath(item, state.isArabic)"
                  ><img
                    :src="appartmentStore.imageFormat(item.thumbnail)"
                    class="img-fluid rounded-2 fixed-height"
                    alt="blog image"
                /></router-link>
              </div>
              <div class="blog-info">
                <span
                  style="color: white !important"
                  class="post-date label bg-seegreen text-light"
                  ><i class="ti ti-calendar"></i>{{ item.created_at }}</span
                >
              </div>
              <div class="blog-body">
                <h4 class="bl-title">
                  <router-link :to="getBlogPath(item, state.isArabic)">{{
                    !state.isArabic ? item.title__en_ : item.title__ar_
                  }}</router-link>
                </h4>
                <p
                  v-html="
                    !state.isArabic
                      ? item.content__en_?.slice(0, 150)
                      : item.content__ar_?.slice(0, 150)
                  "
                  class="my-2 blog-content-text-override"
                ></p>
                <router-link
                  :to="getBlogPath(item, state.isArabic)"
                  class="text-primary fw-medium"
                  >{{ t("blog_continue_reading") }}
                  <i
                    class="fa-solid ms-2"
                    :class="{
                      'fa-arrow-right': !state.isArabic,
                      'fa-arrow-left': state.isArabic,
                    }"
                  ></i
                ></router-link>
              </div>
            </div>
          </div>
        </div>

        <div
          v-if="!state.loading && state.blogData.length >= 1"
          class="row mt-4"
        >
          <div class="col-lg-12 col-md-12 col-sm-12">
            <ul class="pagination p-center">
              <!-- Previous Button -->
              <li class="page-item" :class="{ disabled: state.page === 1 }">
                <a
                  class="page-link"
                  href="#"
                  @click.prevent="changePage(state.page - 1)"
                >
                  <i class="fa-solid fa-arrow-left-long"></i>
                </a>
              </li>

              <!-- Dynamic Page Numbers -->
              <li
                v-for="page in paginationRange"
                :key="page"
                class="page-item"
                :class="{ active: state.page === page }"
              >
                <a
                  v-if="page !== '...'"
                  class="page-link"
                  href="#"
                  @click.prevent="changePage(page)"
                >
                  {{ page }}
                </a>
                <span v-else class="page-link">...</span>
              </li>

              <!-- Next Button -->
              <li
                class="page-item"
                :class="{ disabled: state.page === state.total_pages }"
              >
                <a
                  class="page-link"
                  href="#"
                  @click.prevent="changePage(state.page + 1)"
                >
                  <i class="fa-solid fa-arrow-right-long"></i>
                </a>
              </li>
            </ul>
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
import FooterDark from "@/components/footer/footer-dark.vue";
import FooterTop from "@/components/footer/footer-top.vue";
import NavbarDark from "@/components/navbar/navbar-dark.vue";
import ScrollToTop from "@/components/scroll-to-top.vue";
import { reactive, onMounted, onUnmounted, computed, watch } from "vue";
import { useAppartmentStore } from "@/stores/Store";
import { useToast } from "primevue/usetoast";
import { useI18n } from "vue-i18n";
import { useLanguageStore } from "@/stores/languageStore";
import { useHead } from "@vueuse/head";
import { usePageSeo } from "@/composables/usePageSeo";
import { getBlogPath } from "@/utils/blog";
import bg from "@/assets/img/mediacenter.png";

const { t } = useI18n();
const toast = useToast();
const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();

const state = reactive({
  blogData: [],
  blogCount: 0,
  page: 1,
  page_size: 6,
  skeletonArray: [...Array(6)],
  total_pages: 0,
  loading: false,
  isArabic: computed(() => languageStore.isArabic),
  languageChanged: computed(() => languageStore.languageChanged),
  bg: localStorage.getItem("cachedBg") || "",
  settings: {},
});

// Function to update head
const updateHead = () => {
  if (!state.settings || Object.keys(state.settings).length === 0) return;

  useHead({
    title: state.isArabic
      ? `${state.settings.website_name__ar_} - ${t("blog_title")}`
      : `${state.settings.website_name__en_} - ${t("blog_title")}`,
    meta: [
      {
        name: "description",
        content: state.isArabic
          ? state.settings.blog_description__ar_ ||
            state.settings.media_center_description__ar_ ||
            state.settings.home_description__ar_
          : state.settings.blog_description__en_ ||
            state.settings.media_center_description__en_ ||
            state.settings.home_description__en_,
      },
      {
        name: "keywords",
        content: state.isArabic
          ? state.settings.media_center_keywords__ar_ ||
            state.settings.home_keyword__ar_
          : state.settings.media_center_keywords__en_ ||
            state.settings.home_keyword__en_,
      },
    ],
  });
};

usePageSeo("blog", t("blog_title"));

watch(
  () => state.settings,
  () => {
    updateHead();
  }
);

watch(
  () => state.isArabic,
  () => {
    updateHead();
  }
);

const getBlogs = async () => {
  state.loading = true;
  appartmentStore.getBlogs(state.page, state.page_size).subscribe(
    async (response) => {
      state.blogData = response.data.message.data.blogs;
      state.blogCount = response.data.message.data.total_count;
      state.total_pages = Math.ceil(state.blogCount / state.page_size);
      state.loading = false;
    },
    () => {
      toast.add({
        severity: "error",
        summary: "blogs error",
        detail: "Failed to get blogs!",
        life: 3000,
      });
      state.loading = false;
    }
  );
};

const changePage = (page) => {
  if (page >= 1 && page <= state.total_pages) {
    window.scrollTo(0, 0);
    state.page = page;
    getBlogs();
  }
};

const paginationRange = computed(() => {
  const total = state.total_pages;
  const current = state.page;

  if (total <= 5) {
    return Array.from({ length: total }, (_, i) => i + 1);
  }

  if (current <= 3) {
    return [1, 2, 3, "...", total];
  }

  if (current >= total - 2) {
    return [1, "...", total - 2, total - 1, total];
  }

  return [1, "...", current - 1, current, current + 1, "...", total];
});

onMounted(async () => {
  if (
    appartmentStore.settings &&
    Object.keys(appartmentStore.settings).length > 0
  ) {
    state.settings = appartmentStore.settings;
    const home_image = appartmentStore?.settings?.home_image || "";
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
        state.settings = response.data.message.data.settings;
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
  getBlogs();
});

onUnmounted(() => {
  appartmentStore.filters = {};
});
</script>

<style scoped>
.cover-one {
  position: relative;
  padding: 80px 0;
}

.cover-one .container {
  position: relative;
  z-index: 2;
}

/* Apply gold theme and consistent padding to page title */
.page-title {
  background-color: #bfa05d; /* Match contact page */
  color: white; /* Match contact page */
  padding: 2rem 0; /* Match contact page */
  margin-bottom: 0; /* Optional: Ensure no bottom margin if needed */
}

/* Ensure title and subtitle within use white color */
.page-title .ipt-title,
.page-title .ipn-subtitle {
  color: white; /* Override potential defaults */
}

/* Keep other existing scoped styles if any */
.blog-wrap-grid {
  background: #fff;
  border-radius: 8px;
  transition: all 0.3s ease;
}

/* Removed hover effect */
/*
.blog-wrap-grid:hover {
  transform: translateY(-5px);
}
*/

.blog-thumb {
  position: relative;
  overflow: hidden;
  border-radius: 8px 8px 0 0;
}

.blog-info {
  padding: 1rem;
}

.blog-body {
  padding: 0 1.5rem 1.5rem 1.5rem;
}

.post-date {
  background-color: #bfa05d !important;
  padding: 0.4rem 1rem;
  border-radius: 4px;
  font-size: 0.9rem;
}

.post-date i {
  margin-right: 0.5rem;
}

.bl-title {
  margin: 0.5rem 0;
  font-size: 1.25rem;
}

.bl-title a {
  color: #333;
  text-decoration: none;
  transition: color 0.3s ease;
}

.bl-title a:hover {
  color: #bfa05d;
}

.text-primary {
  color: #bfa05d !important;
  text-decoration: none;
  transition: all 0.3s ease;
}

.text-primary:hover {
  color: #9a815a !important;
}

.shadow {
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1) !important;
}

/* Pagination Styles */
.pagination .page-item.active .page-link {
  background-color: #bfa05d;
  border-color: #bfa05d;
  color: white;
}

.pagination .page-link {
  color: #bfa05d;
  transition: all 0.3s ease;
}

.pagination .page-link:hover {
  background-color: #bfa05d;
  border-color: #bfa05d;
  color: white;
}

.pagination .page-item.disabled .page-link {
  color: #6c757d;
  pointer-events: none;
  background-color: #fff;
  border-color: #dee2e6;
}

.pagination .fa-arrow-left-long,
.pagination .fa-arrow-right-long {
  color: inherit;
}

.pagination {
  gap: 5px;
}

.page-link {
  border-radius: 4px;
}

/* RTL override for page title alignment */
[dir="rtl"] .page-title-content {
  text-align: right;
}
.fixed-height {
  height: 250px;
  width: 100%;
}
p {
  color: #999 !important;
}

.blog-wrap-grid .blog-body .blog-content-text-override,
.blog-wrap-grid .blog-body p.blog-content-text-override,
div.blog-wrap-grid div.blog-body p.blog-content-text-override.my-2 {
  color: #4e5c79 !important;
  font-size: 15px !important;
  font-weight: 400 !important;
}
</style>
