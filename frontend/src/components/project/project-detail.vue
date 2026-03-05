<template>
  <div class="project-detail-wrapper">
    <!-- Hero Section with Project Image -->
    <section class="hero-image-section p-0">
      <div
        v-if="!state.loader"
        class="hero-background"
        :style="{
          background: `linear-gradient(to bottom, rgba(0, 0, 0, 0.2), rgba(0, 0, 0, 0.3)), url(${projectImage}) no-repeat`,
          backgroundSize: 'cover',
          maxHeight: '350px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }"
      >
        <div
          class="text-center text-white"
          style="
            padding-top: 10rem;
            padding-bottom: 10rem;
            color: white !important;
          "
        >
          <h1 class="mb-4" style="color: white !important">
            {{ projectName }}
          </h1>
          <span class="badge bg-primary me-2">{{ projectType }}</span>
          <span class="badge bg-success">{{ projectStatus }}</span>
        </div>
      </div>
      <div v-else class="skeleton-image w-100" style="height: 400px"></div>
    </section>

    <!-- Project Details Content -->
    <section class="py-5">
      <div class="container">
        <!-- Project Overview -->
        <div class="row mb-5 pb-4 border-bottom">
          <div class="col-12">
            <div class="project-content">
              <h2 v-if="!state.loader" class="section-title mb-4">
                {{ t("project_overview") }}
              </h2>
              <div v-else class="skeleton-title mb-4"></div>

              <div v-if="!state.loader" class="row">
                <div class="col-lg-4 col-md-6 col-sm-12 mb-4">
                  <div
                    class="info-card p-3 h-100 rounded shadow-sm border-start border-primary border-3"
                  >
                    <div class="d-flex mb-3">
                      <div class="flex-shrink-0">
                        <i
                          class="fas fa-map-marker-alt text-primary me-2 fa-lg"
                        ></i>
                      </div>
                      <div class="flex-grow-1">
                        <h6
                          class="mb-0 mx-1 mb-1"
                          :class="{ 'mx-2': state.isArabic }"
                        >
                          {{ t("location") }}
                        </h6>
                        <p class="mb-0">{{ projectLocation }}</p>
                      </div>
                    </div>

                    <div class="d-flex mb-0">
                      <div class="flex-shrink-0">
                        <i class="fas fa-map text-primary me-2 fa-lg"></i>
                      </div>
                      <div class="flex-grow-1">
                        <h6
                          class="mb-0 mx-1 mb-1"
                          :class="{ 'mx-2': state.isArabic }"
                        >
                          {{ t("area") }}
                        </h6>
                        <p class="mb-0">{{ projectArea }}</p>
                      </div>
                    </div>
                  </div>
                </div>

                <div class="col-lg-4 col-md-6 col-sm-12 mb-4">
                  <div
                    class="info-card p-3 h-100 rounded shadow-sm border-start border-primary border-3"
                  >
                    <div class="d-flex mb-3">
                      <div class="flex-shrink-0">
                        <i class="fas fa-building text-primary me-2 fa-lg"></i>
                      </div>
                      <div class="flex-grow-1">
                        <h6
                          class="mb-0 mx-1 mb-1"
                          :class="{ 'mx-2': state.isArabic }"
                        >
                          {{ t("type") }}
                        </h6>
                        <p class="mb-0">{{ projectType }}</p>
                      </div>
                    </div>

                    <div class="d-flex mb-0">
                      <div class="flex-shrink-0">
                        <i class="fas fa-tag text-primary me-2 fa-lg"></i>
                      </div>
                      <div class="flex-grow-1">
                        <h6
                          class="mb-0 mx-1 mb-1"
                          :class="{ 'mx-2': state.isArabic }"
                        >
                          {{ t("status") }}
                        </h6>
                        <p class="mb-0">{{ projectStatus }}</p>
                      </div>
                    </div>
                  </div>
                </div>

                <div
                  class="col-lg-4 col-md-6 col-sm-12 mb-4"
                >
                  <div
                    class="info-card p-3 h-100 rounded shadow-sm border-start border-primary border-3"
                  >
                    <div class="d-flex mb-3">
                      <div class="flex-shrink-0">
                        <i class="fas fa-search text-primary me-2 fa-lg"></i>
                      </div>
                      <div class="flex-grow-1">
                        <h6
                          class="mb-0 mx-1 mb-1"
                          :class="{ 'mx-2': state.isArabic }"
                        >
                          {{ t("video") }}
                        </h6>
                        <div class="mt-2 d-flex flex-column mt-4">
                          <!-- <a
                            :href="projectVideo"
                            target="_blank"
                            class="btn btn-sm btn-primary px-3"
                          >
                            {{ t("watch_video") }}
                          </a> -->

                          <button
                            @click="navigateToGridPage"
                            style="color: white !important"
                            class="btn btn-sm btn-reserve px-3 py-4 fs-6"
                          >
                            {{ t("view_properties") }}
                          </button>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>
              </div>

              <div v-else>
                <div class="row">
                  <div class="col-lg-4 col-md-6 col-sm-12 mb-4">
                    <div class="skeleton-card p-3 rounded">
                      <div class="skeleton-text mb-2"></div>
                      <div class="skeleton-text"></div>
                    </div>
                  </div>
                  <div class="col-lg-4 col-md-6 col-sm-12 mb-4">
                    <div class="skeleton-card p-3 rounded">
                      <div class="skeleton-text mb-2"></div>
                      <div class="skeleton-text"></div>
                    </div>
                  </div>
                  <div class="col-lg-4 col-md-6 col-sm-12 mb-4">
                    <div class="skeleton-card p-3 rounded">
                      <div class="skeleton-text mb-2"></div>
                      <div class="skeleton-text"></div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Project Description -->
        <div class="row mb-5 pb-4 border-bottom">
          <div class="col-12">
            <h2 v-if="!state.loader" class="section-title mb-4">
              {{ t("project_description") }}
            </h2>
            <div v-else class="skeleton-title mb-4"></div>

            <div
              v-if="!state.loader"
              class="project-description"
              v-html="projectDescription"
            ></div>
            <div v-else>
              <div class="skeleton-text mb-2"></div>
              <div class="skeleton-text mb-2"></div>
              <div class="skeleton-text"></div>
            </div>
          </div>
        </div>

        <!-- Video Section (if available) -->
        <div
          v-if="projectVideo && !state.loader"
          class="row justify-content-center mb-5 pb-4 border-bottom"
        >
          <div class="col-12">
            <h2 class="section-title mb-4">{{ t("project_video") }}</h2>
            <div
              class="video-placeholder-container mt-4 shadow-sm rounded overflow-hidden"
            >
              <!-- Placeholder with Play Button -->
              <div
                v-if="!showVideo"
                class="video-placeholder d-flex justify-content-center align-items-center"
                @click="showVideo = true"
                :style="{ backgroundImage: 'url(' + projectImage + ')' }"
              >
                <i class="fas fa-play-circle play-icon"></i>
              </div>

              <!-- Video Iframe (Conditional) -->
              <div v-if="showVideo" class="video-iframe-container">
                <iframe
                  :src="`https://www.youtube.com/embed/${getYouTubeVideoId(
                    projectVideo
                  )}?autoplay=1`"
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

        <!-- Location Map (if coordinates available) -->
        <div
          v-if="projectLatitude && projectLongitude && !state.loader"
          class="row my-5"
        >
          <div class="col-12">
            <h2 class="section-title mb-4">{{ t("project_location") }}</h2>
            <div
              class="map-container shadow-sm rounded overflow-hidden"
              style="height: 400px"
            >
              <iframe
                :src="`https://www.google.com/maps?q=${projectLatitude},${projectLongitude}&hl=en&z=14&output=embed`"
                width="100%"
                height="100%"
                style="border: 0"
                allowfullscreen=""
                loading="lazy"
                referrerpolicy="no-referrer-when-downgrade"
              >
              </iframe>
            </div>
          </div>
        </div>

        <!-- Project Media Gallery -->
        <div
          v-if="!state.loader && projectMedia.length > 0"
          class="row my-5 pt-3"
        >
          <div class="col-12">
            <h2 class="section-title mb-4">{{ t("project_gallery") }}</h2>
            <div class="row g-3">
              <div
                v-for="(image, index) in projectMedia"
                :key="index"
                class="col-md-4 col-sm-6"
              >
                <div
                  class="gallery-item shadow-sm rounded overflow-hidden"
                  @click="openImageViewer(index)"
                >
                  <img
                    :src="formatImageUrl(image?.media ? image?.media : '')"
                    class="img-fluid w-100"
                    style="height: 200px; object-fit: cover"
                    :alt="`Photo of ${projectName}`"
                  />
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Image Viewer Modal -->
        <div
          v-if="showImageViewer"
          class="image-viewer-modal"
          @click="closeImageViewer"
        >
          <div class="image-viewer-content" @click.stop>
            <div class="zoom-controls">
              <button
                @click.stop="zoomIn"
                class="zoom-button"
                :disabled="scale >= 3"
              >
                <svg
                  width="20"
                  height="20"
                  viewBox="0 0 24 24"
                  fill="none"
                  xmlns="http://www.w3.org/2000/svg"
                >
                  <path
                    d="M15 3L21 3M21 3V9M21 3L13 11"
                    stroke="currentColor"
                    stroke-width="2"
                    stroke-linecap="round"
                    stroke-linejoin="round"
                  />
                  <path
                    d="M9 21L3 21M3 21L3 15M3 21L11 13"
                    stroke="currentColor"
                    stroke-width="2"
                    stroke-linecap="round"
                    stroke-linejoin="round"
                  />
                </svg>
              </button>
              <button
                @click.stop="zoomOut"
                class="zoom-button"
                :disabled="scale <= 1"
              >
                <svg
                  width="20"
                  height="20"
                  viewBox="0 0 24 24"
                  fill="none"
                  xmlns="http://www.w3.org/2000/svg"
                >
                  <path
                    d="M3 21L3 15M3 21L9 21M3 21L11 13"
                    stroke="currentColor"
                    stroke-width="2"
                    stroke-linecap="round"
                    stroke-linejoin="round"
                  />
                  <path
                    d="M21 3L15 3M21 3L21 9M21 3L13 11"
                    stroke="currentColor"
                    stroke-width="2"
                    stroke-linecap="round"
                    stroke-linejoin="round"
                  />
                </svg>
              </button>
              <button
                @click.stop="resetZoom"
                class="zoom-button"
                v-if="scale > 1"
              >
                <svg
                  width="20"
                  height="20"
                  viewBox="0 0 24 24"
                  fill="none"
                  xmlns="http://www.w3.org/2000/svg"
                >
                  <path
                    d="M9 9L15 15M15 9L9 15"
                    stroke="currentColor"
                    stroke-width="2"
                    stroke-linecap="round"
                  />
                  <path
                    d="M12 22C17.5228 22 22 17.5228 22 12C22 6.47715 17.5228 2 12 2C6.47715 2 2 6.47715 2 12C2 17.5228 6.47715 22 12 22Z"
                    stroke="currentColor"
                    stroke-width="2"
                  />
                </svg>
              </button>
            </div>
            <button class="close-button" @click.stop="closeImageViewer">
              <svg
                width="24"
                height="24"
                viewBox="0 0 24 24"
                fill="none"
                xmlns="http://www.w3.org/2000/svg"
              >
                <path
                  d="M6 6L18 18M6 18L18 6"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                />
              </svg>
            </button>
            <button
              class="nav-arrow left"
              @click.stop="prevImage"
              :disabled="currentIndex === 0"
            >
              <svg
                width="24"
                height="24"
                viewBox="0 0 24 24"
                fill="none"
                xmlns="http://www.w3.org/2000/svg"
              >
                <path
                  d="M15 6L9 12L15 18"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                  stroke-linejoin="round"
                />
              </svg>
            </button>
            <div
              class="viewer-image-container"
              @mousedown="handleMouseDown"
              @mousemove="handleMouseMove"
              @mouseup="handleMouseUp"
              @mouseleave="handleMouseUp"
              @wheel="handleWheel"
            >
              <img
                :src="
                  formatImageUrl(currentImage?.media ? currentImage?.media : '')
                "
                class="viewer-image"
                alt="project image"
              />
            </div>
            <button
              class="nav-arrow right"
              @click.stop="nextImage"
              :disabled="currentIndex === projectMedia.length - 1"
            >
              <svg
                width="24"
                height="24"
                viewBox="0 0 24 24"
                fill="none"
                xmlns="http://www.w3.org/2000/svg"
              >
                <path
                  d="M9 6L15 12L9 18"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                  stroke-linejoin="round"
                />
              </svg>
            </button>
            <div class="thumbnail-strip">
              <div
                v-for="(image, index) in projectMedia"
                :key="index"
                class="thumbnail-item"
                :class="{ active: currentIndex === index }"
                @click.stop="openImageViewer(index)"
              >
                <img
                  :src="formatImageUrl(image?.media ? image?.media : '')"
                  class="thumbnail-image"
                  :alt="`Photo of ${projectName}`"
                />
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { reactive, ref, computed, onMounted, watch, onUnmounted } from "vue";
import { useI18n } from "vue-i18n";
import { useToast } from "primevue/usetoast";
import { useRoute, useRouter } from "vue-router";
import { useAppartmentStore } from "@/stores/Store";
import { useLanguageStore } from "@/stores/languageStore";
import { useHead } from "@vueuse/head";

const { t } = useI18n();
const toast = useToast();
const route = useRoute();
const router = useRouter();
const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();

const state = reactive({
  project: {},
  loader: false,
  isArabic: computed(() => languageStore.isArabic),
  languageChanged: computed(() => languageStore.languageChanged),
});

const projectMedia = ref([]);
const showVideo = ref(false);

// Computed properties for accessing project data with proper language
const projectName = computed(() => {
  return !state.isArabic
    ? state.project.project_name
    : state.project.project_name__ar_;
});

const projectLocation = computed(() => {
  return !state.isArabic
    ? state.project.location__en_
    : state.project.location__ar_;
});

const projectDescription = computed(() => {
  return !state.isArabic
    ? state.project.description__en_
    : state.project.description__ar_;
});

const projectType = computed(() => {
  if (!state.project.type) return "";
  return !state.isArabic
    ? state.project.type.split("/")[0].trim()
    : state.project.type.split("/")[1].trim();
});

const projectStatus = computed(() => {
  if (!state.project.status) return "";
  return !state.isArabic
    ? state.project.status.split("/")[0].trim()
    : state.project.status.split("/")[1].trim();
});

const projectArea = computed(() =>
  state.isArabic ? state.project.area_ar : state.project.area_name
);
const projectVideo = computed(() => state.project?.video || "");
const projectImage = computed(() =>
  formatImageUrl(state.project?.media ? state.project.media[0]?.media : "")
);
const projectLatitude = computed(() => state.project.latitude);
const projectLongitude = computed(() => state.project.longitude);

// Watch for language changes to refresh data
watch(
  () => state.languageChanged,
  async () => {
    await getProjectDetails();
  }
);

// SEO metadata with useHead
const updateHeadMetadata = () => {
  useHead({
    title: projectName.value || "Project Details",
    meta: [
      {
        name: "description",
        content: projectDescription.value
          ? projectDescription.value.replace(/<[^>]*>/g, "").substring(0, 160)
          : "Explore project details, location, amenities and available properties",
      },
      { property: "og:title", content: projectName.value || "Project Details" },
      {
        property: "og:description",
        content: projectDescription.value
          ? projectDescription.value.replace(/<[^>]*>/g, "").substring(0, 160)
          : "Explore project details, location, amenities and available properties",
      },
      { property: "og:image", content: projectImage.value || "" },
      { property: "og:type", content: "website" },
      { property: "og:url", content: window.location.href },
      { name: "twitter:card", content: "summary_large_image" },
      {
        name: "twitter:title",
        content: projectName.value || "Project Details",
      },
      {
        name: "twitter:description",
        content: projectDescription.value
          ? projectDescription.value.replace(/<[^>]*>/g, "").substring(0, 160)
          : "Explore project details, location, amenities and available properties",
      },
      { name: "twitter:image", content: projectImage.value || "" },
    ],
  });
};

// Watch for project data changes to update head metadata
watch(
  [() => state.project, () => state.isArabic],
  () => {
    if (state.project && !state.loader) {
      updateHeadMetadata();
    }
  },
  { deep: true }
);

// Format image URL based on API structure
const formatImageUrl = (url) => {
  return appartmentStore.imageFormat(url);
};

// Extract YouTube video ID from URL
const getYouTubeVideoId = (url) => {
  try {
    const urlObj = new URL(url);
    return urlObj.searchParams.get("v");
  } catch (error) {
    console.error("Error parsing URL:", error);
    return null;
  }
};

// Get project details from API
const getProjectDetails = async () => {
  const projectName = route.params.id;
  if (!projectName) return;

  state.loader = true;
  appartmentStore.getProjectByName(projectName).subscribe(
    async (response) => {
      state.project = response.data.message.data.project;
      if (state.project.media && Array.isArray(state.project.media)) {
        projectMedia.value = state.project.media;
      }
      state.loader = false;
      updateHeadMetadata();
    },
    () => {
      toast.add({
        severity: "error",
        summary: "Project error",
        detail: "Failed to get project information!",
        life: 3000,
      });
      state.loader = false;
    }
  );
};

// Image Viewer functionality
const showImageViewer = ref(false);
const currentIndex = ref(0);
const currentImage = computed(() => projectMedia.value[currentIndex.value]);
const scale = ref(1);
const isDragging = ref(false);
const startX = ref(0);
const startY = ref(0);
const translateX = ref(0);
const translateY = ref(0);

const openImageViewer = (index) => {
  currentIndex.value = index;
  showImageViewer.value = true;
  document.body.style.overflow = "hidden";
  // Reset zoom and position when opening new image
  scale.value = 1;
  translateX.value = 0;
  translateY.value = 0;
};

const closeImageViewer = () => {
  showImageViewer.value = false;
  document.body.style.overflow = "";
  // Reset zoom and position when closing
  scale.value = 1;
  translateX.value = 0;
  translateY.value = 0;
};

const zoomIn = () => {
  scale.value = Math.min(scale.value + 0.5, 3);
};

const zoomOut = () => {
  scale.value = Math.max(scale.value - 0.5, 1);
};

const resetZoom = () => {
  scale.value = 1;
  translateX.value = 0;
  translateY.value = 0;
};

const handleMouseDown = (e) => {
  if (scale.value > 1) {
    isDragging.value = true;
    startX.value = e.clientX - translateX.value;
    startY.value = e.clientY - translateY.value;
  }
};

const handleMouseMove = (e) => {
  if (isDragging.value) {
    translateX.value = e.clientX - startX.value;
    translateY.value = e.clientY - startY.value;
  }
};

const handleMouseUp = () => {
  isDragging.value = false;
};

const handleWheel = (e) => {
  if (e.ctrlKey) {
    e.preventDefault();
    if (e.deltaY < 0) {
      zoomIn();
    } else {
      zoomOut();
    }
  }
};

const prevImage = () => {
  if (currentIndex.value > 0) {
    currentIndex.value--;
    // Reset zoom and position when changing image
    resetZoom();
  }
};

const nextImage = () => {
  if (currentIndex.value < projectMedia.value.length - 1) {
    currentIndex.value++;
    // Reset zoom and position when changing image
    resetZoom();
  }
};

// Handle keyboard navigation
const handleKeyDown = (e) => {
  if (!showImageViewer.value) return;

  switch (e.key) {
    case "ArrowLeft":
      prevImage();
      break;
    case "ArrowRight":
      nextImage();
      break;
    case "Escape":
      closeImageViewer();
      break;
  }
};

onMounted(async () => {
  await getProjectDetails();
  window.addEventListener("keydown", handleKeyDown);
});

onUnmounted(() => {
  window.removeEventListener("keydown", handleKeyDown);
});

// Navigation function
const navigateToGridPage = () => {
  // You can add any data you need to pass to the grid page
  !state.isArabic
    ? (appartmentStore.filters["project_name"] = projectName)
    : (appartmentStore.filters["project_name__ar_"] = projectName);
  // Navigate to grid page with params
  router.push("/grid");
};
</script>

<style scoped>
.section-title {
  color: #bfa05d;
  font-size: 1.75rem;
  font-weight: 600;
  margin-bottom: 1.5rem;
}

.project-detail-wrapper {
  background-color: #f8f9fa;
}

.hero-background {
  background-position: center;
}

.project-content {
  margin-bottom: 1.5rem;
}

.badge {
  font-size: 0.85rem;
  font-weight: 500;
  padding: 0.4rem 1rem;
  margin-right: 0.4rem;
  color: white !important;
}

.shadow-sm {
  box-shadow: 0 0.125rem 0.25rem rgba(0, 0, 0, 0.075) !important;
}

/* Enhanced video styling */
.video-placeholder-container {
  position: relative;
  width: 100%;
  padding-bottom: 56.25%; /* 16:9 aspect ratio */
  height: 0;
  background-color: rgba(0, 0, 0, 0.7);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
  border-radius: 8px;
  overflow: hidden;
  transition: all 0.4s ease;
}

.video-placeholder-container:hover {
  /* transform: translateY(-5px); */
  box-shadow: 0 15px 40px rgba(0, 0, 0, 0.2);
}

.video-placeholder {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-size: cover;
  background-position: center;
  cursor: pointer;
  display: flex;
  justify-content: center;
  align-items: center;
}

.video-placeholder::after {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(
    to bottom,
    rgba(0, 0, 0, 0.1),
    rgba(0, 0, 0, 0.5)
  );
  z-index: 1;
}

.play-icon {
  font-size: 4.5rem;
  color: #bfa05d;
  opacity: 0.9;
  filter: drop-shadow(0 0 15px rgba(0, 0, 0, 0.4));
  transition: all 0.3s ease;
  z-index: 2;
  position: relative;
}

.video-placeholder:hover .play-icon {
  transform: scale(1.15);
  color: #bfa05d;
  opacity: 1;
}

.video-iframe-container {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
}

.gallery-item {
  transition: transform 0.3s ease;
  cursor: pointer;
}

/* Image Viewer Modal Styles */
.image-viewer-modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 9999;
  backdrop-filter: blur(5px);
}

.image-viewer-content {
  position: relative;
  max-width: 90%;
  max-height: 90%;
  display: flex;
  flex-direction: column;
  align-items: center;
  background: transparent;
  padding: 20px;
}

.viewer-image-container {
  position: relative;
  max-width: 100%;
  max-height: 80vh;
  overflow: hidden;
  cursor: grab;
  border-radius: 8px;
  box-shadow: 0 0 20px rgba(0, 0, 0, 0.2);
}

.viewer-image-container:active {
  cursor: grabbing;
}

.viewer-image {
  max-width: 100%;
  max-height: 80vh;
  object-fit: contain;
  transition: transform 0.3s ease;
  transform-origin: center center;
  transform: scale(v-bind(scale))
    translate(v-bind(translateX + "px"), v-bind(translateY + "px"));
}

.zoom-controls {
  position: absolute;
  top: 20px;
  right: 20px;
  display: flex;
  gap: 10px;
  z-index: 10000;
}

.zoom-button {
  background: rgba(191, 160, 93, 0.8);
  border: none;
  color: white;
  padding: 10px;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
}

.zoom-button:hover:not(:disabled) {
  background: rgba(191, 160, 93, 1);
  transform: scale(1.1);
}

.zoom-button:disabled {
  opacity: 0.3;
  cursor: not-allowed;
  background: rgba(191, 160, 93, 0.4);
}

.close-button {
  position: absolute;
  top: 20px;
  right: 20px;
  color: white;
  cursor: pointer;
  z-index: 10000;
  transition: all 0.3s ease;
  background: rgba(191, 160, 93, 0.8);
  border: none;
  border-radius: 50%;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.close-button:hover {
  background: rgba(191, 160, 93, 1);
  transform: scale(1.1);
}

/* Thumbnail strip styles */
.thumbnail-strip {
  display: flex;
  gap: 10px;
  margin-top: 20px;
  padding: 10px;
  overflow-x: auto;
  overflow-y: hidden;
  max-width: 100%;
  scrollbar-width: thin;
  scrollbar-color: #bfa05d #f1f1f1;
  background: rgba(191, 160, 93, 0.05);
  border-radius: 8px;
  max-height: 100px;
}

.thumbnail-strip::-webkit-scrollbar {
  height: 6px;
}

.thumbnail-strip::-webkit-scrollbar-track {
  background: #f1f1f1;
  border-radius: 3px;
}

.thumbnail-strip::-webkit-scrollbar-thumb {
  background: #bfa05d;
  border-radius: 3px;
}

.thumbnail-item {
  flex: 0 0 auto;
  width: 80px;
  height: 60px;
  cursor: pointer;
  border-radius: 4px;
  overflow: hidden;
  border: 2px solid transparent;
  transition: all 0.3s ease;
  box-shadow: 0 0 5px rgba(191, 160, 93, 0.1);
}

.thumbnail-item:hover {
  transform: scale(1.05);
  border-color: rgba(191, 160, 93, 0.3);
}

.thumbnail-item.active {
  border-color: #bfa05d;
  box-shadow: 0 0 10px rgba(191, 160, 93, 0.3);
}

.thumbnail-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* Navigation arrows */
.nav-arrow {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  width: 48px;
  height: 48px;
  background: rgba(191, 160, 93, 0.8);
  border: none;
  border-radius: 50%;
  color: white;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s ease;
  z-index: 10000;
}

.nav-arrow:hover:not(:disabled) {
  background: rgba(191, 160, 93, 1);
  transform: translateY(-50%) scale(1.1);
}

.nav-arrow:disabled {
  opacity: 0.3;
  cursor: not-allowed;
  background: rgba(191, 160, 93, 0.4);
}

.nav-arrow.left {
  left: 20px;
}

.nav-arrow.right {
  right: 20px;
}

/* Touch-friendly navigation for mobile */
@media (max-width: 768px) {
  .nav-arrow {
    width: 40px;
    height: 40px;
  }

  .zoom-button {
    width: 36px;
    height: 36px;
    padding: 8px;
  }

  .zoom-button svg {
    width: 18px;
    height: 18px;
  }

  .thumbnail-item {
    width: 60px;
    height: 45px;
  }
}

/* Skeleton loading styles */
.skeleton-image {
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
}

.skeleton-title {
  height: 2rem;
  width: 50%;
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
  border-radius: 4px;
}

.skeleton-text {
  height: 1rem;
  width: 100%;
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
  border-radius: 4px;
  margin-bottom: 0.5rem;
}

@keyframes loading {
  0% {
    background-position: 200% 0;
  }
  100% {
    background-position: -200% 0;
  }
}

/* Card styles for project overview section */
.info-card {
  transition: all 0.3s ease;
  background-color: #ffffff;
  height: 100%;
  position: relative;
  overflow: hidden;
}

.info-card:hover {
  box-shadow: 0 10px 20px rgba(0, 0, 0, 0.05) !important;
}

.info-card .fas {
  color: #bfa05d;
  transition: all 0.3s ease;
}

.info-card h6 {
  color: #555;
  font-weight: 600;
}

.info-card p {
  color: #333;
  font-size: 1.1rem;
}

.skeleton-card {
  background-color: #f8f8f8;
  height: 130px;
}

.btn-primary {
  background-color: #bfa05d;
  border-color: #bfa05d;
  transition: all 0.3s ease;
  color: white !important;
}

.btn-primary:hover {
  background-color: #a88b4e;
  border-color: #a88b4e;
  /* transform: translateY(-2px); */
  box-shadow: 0 5px 10px rgba(191, 160, 93, 0.3);
}

@media (max-width: 768px) {
  .info-card {
    margin-bottom: 15px;
  }
}

/* Button styling */
.btn-reserve {
  background-color: #bfa05d;
  color: white;
  font-weight: 600;
  letter-spacing: 0.5px;
  border: none;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(191, 160, 93, 0.3);
}

.btn-reserve:hover {
  background-color: #a88b4e;
  /* transform: translateY(-3px); */
  box-shadow: 0 8px 20px rgba(191, 160, 93, 0.2);
}

.btn-reserve:active {
  transform: translateY(0);
}

@media (max-width: 576px) {
  .btn-reserve {
    width: 100%;
    padding: 0.75rem 1rem !important;
  }
}
</style>
