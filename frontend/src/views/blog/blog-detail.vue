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
                    alt="blog image"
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
                  <h4 class="bl-title">
                    {{
                      !state.isArabic
                        ? state.blogInfo?.title__en_
                        : state.blogInfo?.title__ar_
                    }}
                  </h4>
                  <p
                    v-html="
                      !state.isArabic
                        ? state.blogInfo.content__en_
                        : state.blogInfo.content__ar_
                    "
                    class="text-dark my-3"
                  ></p>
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

// Function to update head
const updateHead = () => {
  if (!state.blogInfo || Object.keys(state.blogInfo).length === 0) return;

  useHead({
    title: state.isArabic
      ? `${state.settings.website_name__ar_ || ""} - ${
          state.blogInfo?.title__ar_ || ""
        }`
      : `${state.settings.website_name__en_ || ""} - ${
          state.blogInfo?.title__en_ || ""
        }`,
    meta: [
      {
        name: "description",
        content: state.isArabic
          ? state.blogInfo?.excerpt__ar_ ||
            state.settings.blog_description__ar_ ||
            ""
          : state.blogInfo?.excerpt__en_ ||
            state.settings.blog_description__en_ ||
            "",
      },
      {
        name: "keywords",
        content: state.isArabic
          ? state.settings.media_center_keywords__ar_ ||
            state.settings.home_keyword__ar_ ||
            ""
          : state.settings.media_center_keywords__en_ ||
            state.settings.home_keyword__en_ ||
            "",
      },
    ],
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

// Watch for changes in blog data or language to update head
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
  await getBlogByName(route.params.id);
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

.bl-title {
  margin: 0.5rem 0;
  font-size: 1.5rem;
  color: #333;
}

.shadow {
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1) !important;
}

/* RTL override for page title alignment */
[dir="rtl"] .page-title-content {
  text-align: right;
}
</style>
