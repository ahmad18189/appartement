<template>
  <div id="main-wrapper">
    <NavbarDark />

    <section
      class="hero-image-section p-0 image-cover text-center"
      style="padding-top: 7rem !important; padding-bottom: 7rem !important"
      :style="{
        background: `url(${bg}) no-repeat`,
        backgroundSize: 'cover',
      }"
    >
      <div class="container py-2">
        <div class="row">
          <div class="col-lg-12 col-md-12 position-relative z-1">
            <h1 class="mb-4" style="color: white !important">
              {{ t("about_page_subtitle_2") }}
            </h1>
            <a
              type="button"
              style="color: white !important"
              class="btn btn-primary"
              target="_blank"
              :href="state.aboutData?.profile_download_url"
            >
              <i class="fas fa-download me-2 mx-2"></i>
              {{ t("download_button_text") }}
            </a>
          </div>
        </div>
      </div>
    </section>
    <!-- End Hero Image Section -->

    <!-- Hero Image Section -->

    <section class="py-5">
      <div class="container">
        <!-- Revert to two-column layout -->
        <div class="row mb-5 pb-4 border-bottom">
          <div>
            <div class="about-content">
              <h2 v-if="!state.loader" class="section-title mb-4">
                {{ t("about_summary_title") }}
              </h2>
              <div v-else class="skeleton-title mb-4"></div>
              <p v-if="!state.loader">{{ state.aboutData?.summary }}</p>
              <div v-else class="skeleton-text mb-2"></div>
              <div v-if="state.loader" class="skeleton-text"></div>
            </div>
          </div>
        </div>

        <!-- CEO Message (Side-by-Side, Equal Height) -->
        <div class="row mb-2 pb-4 border-bottom d-flex">
          <!-- Image Column -->
          <div class="col-md-5 mb-md-0">
            <img
              v-if="!state.loader"
              :src="state.aboutData?.ceo_image_url"
              class="img-fluid rounded shadow-sm w-100"
              alt="CEO image"
              style="object-fit: cover; max-height: 450px"
            />
            <div v-else class="skeleton-image w-75" style="height: 300px"></div>
          </div>
          <!-- Text Column -->
          <div class="col-md-7 text-center text-md-start mt-md-0">
            <h2
              v-if="!state.loader"
              class="section-title mb-4 mt-4 mt-md-0 d-flex justify-content-start"
            >
              {{ t("about_ceo_message_title") }}
            </h2>
            <div v-else class="skeleton-title mb-4"></div>

            <div
              v-if="!state.loader"
              :class="{
                'text-start': !state.isArabic,
                'text-end': state.isArabic,
              }"
            >
              <p v-html="state.aboutData?.ceo_message"></p>
            </div>
            <div v-else>
              <div class="skeleton-text mb-2"></div>
              <div class="skeleton-text mb-2"></div>
              <div class="skeleton-text"></div>
            </div>
          </div>
        </div>

        <!-- Introductory Video -->
        <div class="row justify-content-center text-center mb-5">
          <div class="col-lg-10 col-md-12">
            <h2 v-if="!state.loader" class="section-title mb-4">
              {{ t("about_video_title") }}
            </h2>
            <div v-else class="skeleton-title mb-4"></div>
            <div
              class="video-placeholder-container mt-4 shadow-sm rounded overflow-hidden"
            >
              <div
                v-if="state.loader"
                class="skeleton-video w-100"
                style="height: 400px"
              ></div>
              <div v-else>
                <!-- Placeholder with Play Button -->
                <div
                  v-if="!showVideo"
                  class="video-placeholder d-flex justify-content-center align-items-center"
                  @click="showVideo = true"
                  :style="{ backgroundImage: 'url(' + state.bg + ')' }"
                >
                  <i class="fas fa-play-circle play-icon"></i>
                </div>

                <!-- Video Iframe (Conditional) -->
                <div v-if="showVideo" class="video-iframe-container">
                  <iframe
                    :src="state.aboutData?.video_url + '?autoplay=1'"
                    style="
                      position: absolute;
                      top: 0;
                      left: 0;
                      width: 100%;
                      height: 100%;
                      border: 0;
                    "
                    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                    allowfullscreen
                  >
                  </iframe>
                </div>
              </div>
            </div>
          </div>
        </div>
        <!-- Our Principles Title -->
        <div class="row text-center mb-4 mt-5">
          <div class="col-12">
            <h2 v-if="!state.loader" class="section-title text-center">
              {{ t("about_principles_title") }}
            </h2>
            <div v-else class="skeleton-title"></div>
          </div>
        </div>

        <!-- First Row of Principles (Vision & Mission) -->
        <div class="row text-center justify-content-between mb-4">
          <div class="col-lg-6 col-md-6 mb-4">
            <div class="principle-box h-100">
              <div v-if="!state.loader" class="principle-icon">
                <i class="fas fa-eye"></i>
              </div>
              <div v-else class="skeleton-icon mb-3"></div>
              <h4 v-if="!state.loader">{{ t("about_vision_title") }}</h4>
              <div v-else class="skeleton-subtitle mb-3"></div>
              <p v-if="!state.loader">{{ state.aboutData?.vision }}</p>
              <div v-else>
                <div class="skeleton-text mb-2"></div>
                <div class="skeleton-text"></div>
              </div>
            </div>
          </div>
          <div class="col-lg-6 col-md-6 mb-4">
            <div class="principle-box h-100">
              <div v-if="!state.loader" class="principle-icon">
                <i class="fas fa-bullseye"></i>
              </div>
              <div v-else class="skeleton-icon mb-3"></div>
              <h4 v-if="!state.loader">{{ t("about_mission_title") }}</h4>
              <div v-else class="skeleton-subtitle mb-3"></div>
              <p v-if="!state.loader">{{ state.aboutData?.mission }}</p>
              <div v-else>
                <div class="skeleton-text mb-2"></div>
                <div class="skeleton-text"></div>
              </div>
            </div>
          </div>
        </div>

        <!-- Second Row of Principles (Goals & Values) -->
        <div
          class="row text-center justify-content-between mb-5 pb-2 border-bottom"
        >
          <div class="col-lg-6 col-md-6 mb-4">
            <div class="principle-box h-100">
              <div v-if="!state.loader" class="principle-icon">
                <i class="fas fa-tasks"></i>
              </div>
              <div v-else class="skeleton-icon mb-3"></div>
              <h4 v-if="!state.loader">{{ t("about_goals_title") }}</h4>
              <div v-else class="skeleton-subtitle mb-3"></div>
              <p v-if="!state.loader">{{ state.aboutData?.goals }}</p>
              <div v-else>
                <div class="skeleton-text mb-2"></div>
                <div class="skeleton-text"></div>
              </div>
            </div>
          </div>
          <div class="col-lg-6 col-md-6 mb-4">
            <div class="principle-box h-100">
              <div v-if="!state.loader" class="principle-icon">
                <i class="fas fa-gem"></i>
              </div>
              <div v-else class="skeleton-icon mb-3"></div>
              <h4 v-if="!state.loader">{{ t("about_values_title") }}</h4>
              <div v-else class="skeleton-subtitle mb-3"></div>
              <p v-if="!state.loader">{{ state.aboutData?.values }}</p>
              <div v-else>
                <div class="skeleton-text mb-2"></div>
                <div class="skeleton-text"></div>
              </div>
            </div>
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
import NavbarDark from "@/components/navbar/navbar-dark.vue";
import FooterTop from "@/components/footer/footer-top.vue";
import FooterDark from "@/components/footer/footer-dark.vue";
import ScrollToTop from "@/components/scroll-to-top.vue";
import { onMounted, computed, reactive, ref, watch } from "vue";
import { useToast } from "primevue/usetoast";
import { useI18n } from "vue-i18n";
import { useAppartmentStore } from "@/stores/Store";
import { useLanguageStore } from "@/stores/languageStore";
import { useHead } from "@vueuse/head";
import { usePageSeo } from "@/composables/usePageSeo";
import bg from "@/assets/img/aboutus.png";

const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();
const toast = useToast();

const { t } = useI18n();
usePageSeo("about_us", t("about_summary_title"));

const showVideo = ref(false);

const state = reactive({
  aboutData: {
    summary: "",
    profile_download_url: "",
    ceo_image_url: "",
    ceo_message: "",
    vision: "",
    mission: "",
    goals: "",
    values: "",
    video_url: "",
  },
  loader: false,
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
      ? `${state.settings.website_name__ar_} - ${t("about_summary_title")}`
      : `${state.settings.website_name__en_} - ${t("about_summary_title")}`,
    meta: [
      {
        name: "description",
        content: state.isArabic
          ? state.settings.about_us_description__ar_ ||
            state.settings.home_description__ar_
          : state.settings.about_description__en_ ||
            state.settings.about_us_description__en_,
      },
      {
        name: "keywords",
        content: state.isArabic
          ? state.settings.about_us_keywords__ar_ ||
            state.settings.home_keyword__ar_
          : state.settings.about_us_keywords__en_ ||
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

watch(
  () => state.languageChanged,
  async () => {
    await getAboutUs();
  }
);

const getAboutUs = async () => {
  state.loader = true;
  state.aboutUs = {};
  appartmentStore.getAboutUs().subscribe(
    async (response) => {
      const aboutUs = response.data.message.data.about_us;
      const ceo_image = aboutUs?.ceo_image || "";
      const intro_video = aboutUs?.intro_video || "";
      state.aboutData.summary = !state.isArabic
        ? aboutUs.title__en_
        : aboutUs.title__ar_;
      state.aboutData.profile_download_url = appartmentStore.imageFormat(
        aboutUs.profile
      );
      state.aboutData.ceo_image_url = appartmentStore
        .imageFormat(ceo_image)
        .replaceAll(" ", "%20");
      state.aboutData.ceo_message = !state.isArabic
        ? aboutUs.ceo_message__en_
        : aboutUs.ceo_message__ar_;
      state.aboutData.vision = !state.isArabic
        ? aboutUs.vision
        : aboutUs.vision__ar_;
      state.aboutData.mission = !state.isArabic
        ? aboutUs.mission
        : aboutUs.mission__ar_;
      state.aboutData.goals = !state.isArabic
        ? aboutUs.goals
        : aboutUs.goals__ar_;
      state.aboutData.values = !state.isArabic
        ? aboutUs.values
        : aboutUs.values__ar_;
      state.aboutData.video_url = `https://www.youtube.com/embed/${getYouTubeVideoId(
        intro_video
      )}`;
      state.loader = false;
    },
    () => {
      toast.add({
        severity: "error",
        summary: "About us error",
        detail: "Failed to get about us info!",
        life: 3000,
      });
      state.loader = false;
    }
  );
};

const getSettings = async () => {
  state.loader = true;
  appartmentStore.getSettings().subscribe(
    async (response) => {
      state.settings = response.data.message.data.settings;
      const home_image = response.data?.message?.data?.settings?.home_image || "";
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
        summary: "settings error",
        detail: "Failed to get settings!",
        life: 3000,
      });
      state.loader = false;
    }
  );
};

const getYouTubeVideoId = (url) => {
  if (!url) return "";
  try {
    const urlObj = new URL(url);
    return urlObj.searchParams.get("v");
  } catch (error) {
    console.error("Error parsing URL:", error);
    return null;
  }
};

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
    await getSettings();
  }
  await getAboutUs();
});
</script>

<style scoped>
.image-style {
  height: 250px;
  max-height: 250px;
  width: 100%;
  object-fit: cover;
}

.blog-wrap-grid {
  background: #fff;
  border-radius: 8px;
  transition: all 0.3s ease;
}

.blog-wrap-grid:hover {
  transform: translateY(-5px);
}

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

.page-title {
  background-color: #bfa05d;
  color: white;
  padding: 2rem 0;
  margin-bottom: 0;
}

.ipt-title {
  font-size: 2.5rem;
  font-weight: 600;
  margin: 0;
  color: white;
}

.ipn-subtitle {
  font-family: "Noto Sans Arabic", serif;
  color: white;
  font-weight: 400;
  font-size: 1.1rem;
  opacity: 1;
  display: block;
  margin-top: 0.5rem;
  font-style: italic;
}

.sec-heading h2 {
  color: #bfa05d;
  font-size: 2rem;
  font-weight: 600;
  margin-bottom: 1rem;
}

.sec-heading.center {
  text-align: center;
  margin-bottom: 3rem;
}

.story-wrap h2 {
  color: #bfa05d;
  font-size: 2rem;
  font-weight: 600;
  margin-bottom: 1.5rem;
}

.icon-mi-left i {
  color: #bfa05d;
}

.icon-mi-left-content h4 {
  color: #333;
  transition: color 0.3s ease;
}

.icon-mi-left:hover h4 {
  color: #bfa05d;
}

.team-grid {
  transition: all 0.3s ease;
}

.team-grid:hover {
  transform: translateY(-5px);
}

.teamgrid-content h4 {
  color: #333;
  transition: color 0.3s ease;
}

.team-grid:hover .teamgrid-content h4 {
  color: #bfa05d;
}

.teamgrid-social ul li a {
  transition: all 0.3s ease;
}

.teamgrid-social ul li a:hover {
  background-color: #bfa05d;
  border-color: #bfa05d;
  color: white;
}

.gray-bg {
  background-color: #f8f9fa;
  padding: 5rem 0;
}

section {
  padding-top: 3rem;
  padding-bottom: 3rem;
}

.icon-mi-left {
  display: flex;
  align-items: flex-start;
  margin-bottom: 2rem;
}

.icon-mi-left i {
  font-size: 2rem;
  margin-right: 1rem;
}

.teamgrid-content {
  padding: 1.5rem;
}

.teamgrid-social {
  padding-bottom: 1.5rem;
}

.teamgrid-social ul {
  display: flex;
  justify-content: center;
  gap: 1rem;
  list-style: none;
  padding: 0;
  margin: 0;
}

.teamgrid-social ul li a {
  width: 35px;
  height: 35px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px solid #ddd;
  border-radius: 50%;
  color: #666;
}

.team-slide .slick-dots {
  bottom: -40px;
}

.slick-dots li button:before {
  font-size: 10px;
  color: #bfa05d;
}

.slick-dots li.slick-active button:before {
  color: #a38a5e;
}

.about-content h2,
.row h4 {
  color: #bfa05d;
  margin-bottom: 1rem;
}

.btn-primary {
  background-color: #bfa05d;
  border-color: #bfa05d;
}

.btn-primary:hover {
  background-color: #a4885a;
}

.row:last-child {
  border-bottom: none !important;
  padding-bottom: 0 !important;
  margin-bottom: 0 !important;
}

/* New Styles for Click-to-Play */
.video-placeholder-container {
  position: relative;
  padding-bottom: 56.25%; /* 16:9 aspect ratio */
  height: 0;
  overflow: hidden;
  max-width: 100%;
  background-image: v-bind("state.bg");
  background-size: cover;
  background-position: center center;
  background-repeat: no-repeat;
  cursor: pointer;
  border-radius: 8px; /* Add rounded corners */
  box-shadow: inset 0 0 10px rgba(0, 0, 0, 0.2); /* Subtle inset shadow */
}

.video-placeholder {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.2); /* Slightly darker initial overlay */
  transition: background-color 0.3s ease;
  display: flex; /* Added for centering play button */
  justify-content: center; /* Added for centering play button */
  align-items: center; /* Added for centering play button */
}

.video-placeholder:hover {
  background-color: rgba(0, 0, 0, 0.4); /* Darker overlay on hover */
}

/* Style the play icon as a button */
.play-icon {
  display: flex; /* Use flex to center triangle */
  justify-content: center;
  align-items: center;
  width: 80px; /* Size of the circle */
  height: 80px; /* Size of the circle */
  background-color: rgba(191, 160, 93, 0.8); /* Semi-transparent gold */
  border-radius: 50%;
  cursor: pointer;
  transition: background-color 0.3s ease, transform 0.3s ease;
}

.play-icon::before {
  content: "\f04b"; /* Font Awesome play icon unicode */
  font-family: "Font Awesome 5 Free"; /* Ensure Font Awesome is loaded */
  font-weight: 900; /* Solid style */
  font-size: 2.5rem; /* Size of the triangle */
  color: white;
  margin-left: 5px; /* Nudge triangle slightly right for centering */
}

.video-placeholder:hover .play-icon {
  background-color: rgba(191, 160, 93, 1); /* Opaque gold on hover */
  transform: scale(1.1);
}

.video-iframe-container {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
}

/* Styles for Hero Image Section */
.hero-image-section {
  /* Optional: Add specific styles if needed beyond inline */
  line-height: 0; /* Remove potential extra space below image */
}

/* Responsive adjustments */
@media (max-width: 767.98px) {
  .hero-image-section img {
    max-height: 350px; /* Reduce hero height on smaller screens */
  }

  /* Add any other mobile-specific style adjustments here */
}

/* Skeleton Loading Styles */
.skeleton-image {
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
  border-radius: 8px;
}

.skeleton-title {
  height: 32px;
  width: 200px;
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
  margin: 0 auto;
  border-radius: 4px;
}

.skeleton-subtitle {
  height: 24px;
  width: 150px;
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
  margin: 0 auto;
  border-radius: 4px;
}

.skeleton-text {
  height: 16px;
  width: 100%;
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
  border-radius: 4px;
  margin-bottom: 8px;
}

.skeleton-icon {
  height: 40px;
  width: 40px;
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
  border-radius: 50%;
  margin: 0 auto;
}

.skeleton-button {
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
  border-radius: 4px;
}

.skeleton-video {
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
  border-radius: 8px;
}

@keyframes loading {
  0% {
    background-position: 200% 0;
  }
  100% {
    background-position: -200% 0;
  }
}

.text-center h1 {
  font-size: 2rem;
  font-weight: bold;
}

.principle-box {
  border-top: 3px solid #eee;
  transition: border-color 0.3s ease;
  background-color: #f8f9fa;
  border-radius: 8px;
  border: 1px solid #eee;
  transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding: 2rem 1.5rem;
}

.principle-box:hover {
  border-top-color: #bfa05d;
  box-shadow: 0 8px 15px rgba(0, 0, 0, 0.05);
  /* transform: translateY(-5px); */
}

.principle-box h4 {
  color: #333;
  margin-bottom: 1rem;
  margin-top: 1rem;
  font-weight: 600;
}

.principle-box p {
  color: #666;
  font-size: 0.95rem;
  line-height: 1.7;
}

.principle-icon {
  color: #bfa05d;
  width: 60px;
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background-color: #f5f0e5;
  margin-bottom: 0.5rem;
}

.principle-icon i {
  font-size: 1.75rem;
}
</style>
