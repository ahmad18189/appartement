<template>
  <div id="main-wrapper">
    <NavbarLight />
    <div
      class="image-cover hero-banner"
      :style="{
        backgroundImage: `linear-gradient(rgba(0, 0, 0, 0.1), rgba(0, 0, 0, 0.12)), url(${state.bg})`,
        backgroundRepeat: 'no-repeat',
        backgroundSize: 'cover',
        backgroundPosition: 'center center',
        minHeight: '100%',
      }"
    >
      <div class="container position-relative">
        <div class="hero-content">
          <h1
            class="mb-0 text-center hero-text-shadow hero-responsive-title"
            style="font-size: clamp(1.8rem, 4vw, 2.8rem)"
          >
            {{ t("index3_title") }}
          </h1>
          <p
            class="text-center mb-2 hero-text-shadow hero-responsive-subtitle pt-1"
            style="font-size: clamp(0.9rem, 2.5vw, 1.3rem)"
          >
            {{ t("index3_subtitle") }}
          </p>
        </div>
        <div class="form-bottom-wrapper">
          <FormTwo />
        </div>
      </div>
    </div>
    <section style="margin-top: 6rem">
      <div class="container">
        <div class="row justify-content-center">
          <div class="col-xl-6 col-lg-7 col-md-10 text-center">
            <div class="sec-heading center">
              <h2>{{ t("index3_discover_title") }}</h2>
              <p>
                {{ t("index3_discover_subtitle") }}
              </p>
            </div>
          </div>
        </div>
        <BestLocation />
      </div>
    </section>

    <section class="bg-light">
      <div class="container">
        <div class="row justify-content-center">
          <div class="col-xl-6 col-lg-7 col-md-10 text-center">
            <div class="sec-heading center">
              <h2>{{ t("index3_dream_title") }}</h2>
              <p>
                {{ t("index3_dream_subtitle") }}
              </p>
            </div>
          </div>
        </div>
        <GridOne />
      </div>
    </section>

    <div class="clearfix"></div>
    <CtaOne :bg="appartmentStore.imageFormat(state.settings?.banner_cta)" />

    <section>
      <div class="container">
        <div class="row justify-content-center">
          <div class="col-lg-7 col-md-10 text-center">
            <div class="sec-heading center">
              <h2>{{ t("index3_updates_title") }}</h2>
              <p>
                {{ t("index3_updates_subtitle") }}
              </p>
            </div>
          </div>
        </div>
        <BlogOne />
      </div>
    </section>
    <FooterTop :bg="'theme-bg'" />
    <FooterDark />
    <ScrollToTop />
  </div>
</template>

<script setup>
import NavbarLight from "@/components/navbar/navbar-light.vue";
import BestLocation from "@/components/best-location.vue";
import GridOne from "@/components/property/grid-one.vue";
import CtaOne from "@/components/cta-one.vue";
import FormTwo from "@/components/form/form-two.vue";
import BlogOne from "@/components/blog-one.vue";
import FooterTop from "@/components/footer/footer-top.vue";
import FooterDark from "@/components/footer/footer-dark.vue";
import ScrollToTop from "@/components/scroll-to-top.vue";
import { useI18n } from "vue-i18n";
import { reactive, onMounted, computed, watch } from "vue";
import { useAppartmentStore } from "@/stores/Store";
import { useLanguageStore } from "@/stores/languageStore";

import { useToast } from "primevue/usetoast";
import { useHead } from "@vueuse/head";
import { usePageSeo } from "@/composables/usePageSeo";

const { t } = useI18n();
const toast = useToast();
const languageStore = useLanguageStore();
usePageSeo("home", t("nav_home"));
const appartmentStore = useAppartmentStore();

const state = reactive({
  loader: false,
  Skeleton: [...Array(1)],
  bg: localStorage.getItem("cachedBg") || "",
  isArabic: computed(() => languageStore.isArabic),
  settings: {},
});

// Function to update head
const updateHead = () => {
  if (!state.settings || Object.keys(state.settings).length === 0) return;

  useHead({
    title: state.isArabic
      ? state.settings.website_name__ar_
      : state.settings.website_name__en_,
    meta: [
      {
        name: "description",
        content: state.isArabic
          ? state.settings.home_description__en_
          : state.settings.home_description__ar_,
      },
      {
        name: "keywords",
        content: state.isArabic
          ? state.settings.home_keyword__ar_
          : state.settings.home_keyword__en_,
      },
    ],
  });
};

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

const getSettings = async () => {
  state.loader = true;
  appartmentStore.getSettings().subscribe(
    async (response) => {
      state.settings = response.data.message.data.settings;
      const home_image = state?.settings?.home_image || "";
      state.bg = appartmentStore
        .imageFormat(home_image)
        .replaceAll(" ", "%20");
      const old_image = localStorage.getItem("cachedBg");
      if (old_image !== state.bg) {
        localStorage.setItem("cachedBg", state.bg);
      }
      state.loader = false;

      // Update head after settings are loaded
      updateHead();
    },
    () => {
      toast.add({
        severity: "error",
        summary: "settings error",
        detail: "Failed to get settings!",
        life: 3000,
      });
      state.loader = false;
    }
  );
};

onMounted(async () => {
  await getSettings();
});
</script>

<style scoped>
/* Apply dark color to all text by default */
div,
p,
span,
h1,
h2,
h3,
h4,
h5,
h6 {
  color: var(--dark-color) !important;
}

/* Center the form in the container */
.position-relative {
  position: relative;
  /* Use a smaller viewport fraction to avoid overflow outside the hero banner */
  min-height: 79vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: 1rem;
  box-sizing: border-box;
}

.hero-content {
  margin-bottom: 30px;
}

.form-bottom-wrapper {
  position: absolute;
  bottom: -5vh;
  left: 0;
  right: 0;
  width: 100%;
}

/* Apply dark color to section headings */
.sec-heading.center h2 {
  color: var(--dark-color) !important; /* Using CSS variable for dark color */
  display: inline-block;
}

/* Apply dark color to paragraphs in section headings */
.sec-heading.center p {
  color: var(--dark-color) !important;
}

/* Exception for header hero section which should have light text for readability */
.hero-banner h1,
.hero-banner p {
  color: #ffffff !important;
}

/* Apply gold color to header text */
.big-header-capt {
  color: var(--primary-color); /* Using CSS variable for gold color */
  display: inline-block;
  margin-bottom: 0;
}

/* Apply gold color to the paragraph */
.big-header-capt + p {
  color: var(--primary-color); /* Using CSS variable for gold color */
  display: inline-block;
  text-align: center;
  margin-bottom: 5px;
}

/* Keep other existing scoped styles */
.hero-search-wrap {
  /* ... */
}
/* ... */

/* Mobile adjustments to stack hero text above form and avoid overlap */
@media (max-width: 768px) {
  .position-relative {
    /* Remove fixed height/flex layout for mobile */
    min-height: auto !important;
    display: block !important;
    padding-top: 7rem;
    padding-bottom: 40px;
  }
  .form-bottom-wrapper {
    /* Make form flow normally below hero text */
    position: relative !important;
    bottom: auto !important;
    margin-top: 20px;
    width: auto;
  }
}

/* Remove default padding and ensure full viewport height for hero banner */
.image-cover.hero-banner {
  padding: 0 !important;
  max-height: 78vh !important;
}
.hero-text-shadow {
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.5);
}
</style>
