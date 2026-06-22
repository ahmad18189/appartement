<template>
  <div id="main-wrapper">
    <NavbarDark />

    <!-- Page Title -->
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
              {{ t("projects") }}
            </h2>
            <span
              class="ipn-subtitle"
              style="color: white !important; font-size: 1.25rem"
              >{{ t("projects_subtitle") }}</span
            >
          </div>
        </div>
      </div>
    </section>
    <!-- End Page Title -->

    <!-- Projects List -->
    <section class="gray-simple">
      <ProjectList />
    </section>

    <FooterTop :bg="'theme-bg'" />
    <FooterDark />
    <ScrollToTop />
  </div>
</template>

<script setup>
import NavbarDark from "@/components/navbar/navbar-dark.vue";
import FooterTop from "@/components/footer/footer-top.vue";
import FooterDark from "@/components/footer/footer-dark.vue";
import ScrollToTop from "@/components/scroll-to-top.vue";
import ProjectList from "@/components/project/project-list.vue";
import { useI18n } from "vue-i18n";
import { onMounted, reactive, watch, computed } from "vue";
import { useAppartmentStore } from "@/stores/Store";
import { useToast } from "primevue/usetoast";
import { useLanguageStore } from "@/stores/languageStore";
import { useHead } from "@vueuse/head";
import { usePageSeo } from "@/composables/usePageSeo";
import bg from "@/assets/img/Projects.png";

const { t } = useI18n();
usePageSeo("projects", t("nav_projects"));
const appartmentStore = useAppartmentStore();
const toast = useToast();
const languageStore = useLanguageStore();

const state = reactive({
  bg: localStorage.getItem("cachedBg") || "",
  loader: false,
  settings: {},
  isArabic: computed(() => languageStore.isArabic),
});

// Function to update head
const updateHead = () => {
  if (!state.settings || Object.keys(state.settings).length === 0) return;

  useHead({
    title: state.isArabic
      ? `${state.settings.website_name__ar_} - ${t("projects")}`
      : `${state.settings.website_name__en_} - ${t("projects")}`,
    meta: [
      {
        name: "description",
        content: state.isArabic
          ? state.settings.projects_description__ar_ ||
            state.settings.home_description__ar_
          : state.settings.projects_description__en_ ||
            state.settings.home_description__en_,
      },
      {
        name: "keywords",
        content: state.isArabic
          ? state.settings.projects_keywords__ar_ ||
            state.settings.home_keyword__ar_
          : state.settings.projects_keywords__en_ ||
            state.settings.home_keyword__en_,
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
      const home_image = response?.data?.message?.data?.settings?.home_image || "";
      state.bg = appartmentStore
        .imageFormat(home_image)
        .replaceAll(" ", "%20");
      const old_image = localStorage.getItem("cachedBg");
      if (old_image !== state.bg) {
        localStorage.setItem("cachedBg", state.bg);
      }
      state.loader = false;

      // Update head after settings are loaded
      // updateHead();
    },
    () => {
      toast.add({
        severity: "error",
        summary: "Settings error",
        detail: "Failed to get settings!",
        life: 3000,
      });
      state.loader = false;
    }
  );
};

onMounted(async () => {
  window.scrollTo(0, 0);
  // await appartmentStore.delay(0.5);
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
    await getSettings();
  }
});
</script>

<style scoped>
.faq-sec {
  padding: 5rem 0;
  position: relative;
}

.faq-title-container {
  position: relative;
  z-index: 2;
}

.ipt-title {
  font-weight: 600;
  margin-bottom: 1rem;
}

.ipn-subtitle {
  font-family: "Noto Sans Arabic", serif;
  font-weight: 400;
  opacity: 0.9;
  display: block;
  margin-top: 0.5rem;
  font-style: italic;
}

.gray-simple {
  padding: 3rem 0;
}
</style>
