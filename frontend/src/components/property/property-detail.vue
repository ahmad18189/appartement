<template>
  <div>
    <div class="property_block_wrap style-2">
      <div class="property_block_wrap_header">
        <router-link
          data-bs-toggle="collapse"
          data-parent="#features"
          data-bs-target="#clOne"
          aria-controls="clOne"
          to="#clOne"
          aria-expanded="false"
          ><h4 class="property_block_title">
            <span class="px-2">{{ t("property_detail_features_title") }}</span>
          </h4></router-link
        >
      </div>
      <div
        id="clOne"
        class="panel-collapse collapse show"
        aria-labelledby="clOne"
      >
        <div class="block-body">
          <ul class="deatil_features">
            <li v-for="(item, index) in state.feature" :key="index">
              <span class="text-dark">{{ item.title }}:</span
              ><strong class="text-primary px-1" style="margin-right: 2px">{{
                item.subtitle
              }}</strong>
            </li>
          </ul>
        </div>
      </div>
    </div>

    <div v-if="props.item.description__en_" class="property_block_wrap style-2">
      <div class="property_block_wrap_header">
        <router-link
          data-bs-toggle="collapse"
          data-parent="#dsrp"
          data-bs-target="#clTwo"
          aria-controls="clTwo"
          to=""
          aria-expanded="true"
          ><h4 class="property_block_title">
            <span class="px-2">{{ t("property_description_title") }}</span>
          </h4></router-link
        >
      </div>
      <div id="clTwo" class="panel-collapse collapse show">
        <div class="block-body">
          <p class="text-dark">
            {{
              !state.isArabic
                ? props.item.description__en_
                : props.item.description__ar_
            }}
          </p>
        </div>
      </div>
    </div>

    <div v-if="props.item.unit_video" class="property_block_wrap style-2">
      <div class="property_block_wrap_header">
        <router-link
          data-bs-toggle="collapse"
          data-parent="#amenities"
          data-bs-target="#clThree"
          aria-controls="clThree"
          to=""
          aria-expanded="false"
          ><h4 class="property_block_title">
            <span class="px-2">{{ t("property_video_title") }}</span>
          </h4></router-link
        >
      </div>
      <div id="clThree" class="panel-collapse show">
        <div class="block-body">
          <div class="property_video">
            <div class="thumb">
              <img
                v-if="props.item.photos[0].media"
                class="pro_img img-fluid w100"
                :src="appartmentStore.imageFormat(props.item.photos[0].media)"
                alt="property video"
              />
              <div
                class="overlay_icon"
                @click="handleOverlayClick"
                style="cursor: pointer"
              >
                <div class="bb-video-box">
                  <div class="bb-video-box-inner">
                    <div class="bb-video-box-innerup">
                      <a
                        ref="playButtonRef"
                        :href="props.item.unit_video"
                        data-bs-toggle="modal"
                        data-bs-target="#popup-video"
                        class="text-primary"
                        ><i class="fa-solid fa-play"></i
                      ></a>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="property_block_wrap style-2">
      <div class="property_block_wrap_header">
        <router-link
          data-bs-toggle="collapse"
          data-parent="#amenities"
          data-bs-target="#clSix"
          aria-controls="clSix"
          to=""
          aria-expanded="false"
          ><h4 class="property_block_title">
            <span class="px-2">{{ t("property_location_title") }}</span>
          </h4></router-link
        >
      </div>
      <div v-if="!state.loader" id="clSix" class="panel-collapse show">
        <div class="block-body">
          <div class="map-container">
            <iframe
              :src="location"
              width="100%"
              height="450"
              style="border: 0"
              allowfullscreen=""
              loading="lazy"
              referrerpolicy="no-referrer-when-downgrade"
            ></iframe>
          </div>
        </div>
      </div>
    </div>

    <div class="property_block_wrap style-2">
      <div class="property_block_wrap_header">
        <router-link
          data-bs-toggle="collapse"
          data-parent="#amenities"
          data-bs-target="#clSeven"
          aria-controls="clSeven"
          to=""
          aria-expanded="false"
          ><h4 class="property_block_title">
            <span class="px-2">{{ t("property_gallery_title") }}</span>
          </h4></router-link
        >
      </div>
      <div id="clSeven" class="panel-collapse show">
        <div class="block-body">
          <ul class="list-gallery-inline">
            <li v-for="(item, index) in props.item.photos" :key="index">
              <a
                href="javascript:void(0)"
                @click="openImageViewer(index)"
                class="mfp-gallery"
              >
                <img
                  v-if="item.media"
                  :src="appartmentStore.imageFormat(item.media)"
                  class="img-fluid mx-auto"
                  alt="property image"
                />
              </a>
            </li>
          </ul>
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
          <button @click.stop="resetZoom" class="zoom-button" v-if="scale > 1">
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
            :src="appartmentStore.imageFormat(currentImage.media)"
            class="viewer-image"
            alt="property image"
          />
        </div>
        <button
          class="nav-arrow right"
          @click.stop="nextImage"
          :disabled="currentIndex === props.item.photos.length - 1"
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
            v-for="(photo, index) in props.item.photos"
            :key="index"
            class="thumbnail-item"
            :class="{ active: currentIndex === index }"
            @click.stop="openImageViewer(index)"
          >
            <img
              :src="appartmentStore.imageFormat(photo.media)"
              class="thumbnail-image"
              alt="property image"
            />
          </div>
        </div>
      </div>
    </div>

    <div
      class="modal fade"
      id="popup-video"
      tabindex="-1"
      role="dialog"
      aria-labelledby="popupvideo"
      aria-hidden="true"
      ref="modalRef"
    >
      <div
        v-if="props.item.unit_video"
        class="modal-dialog modal-dialog-centered"
        role="document"
      >
        <div class="modal-content" id="popupvideo">
          <iframe
            ref="iframeRef"
            class="embed-responsive-item full-width"
            height="480"
            :src="`https://www.youtube.com/embed/${unit_video_format()}?rel=0`"
            frameborder="0"
            allowfullscreen
          ></iframe>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import {
  defineProps,
  onMounted,
  reactive,
  ref,
  computed,
  onUnmounted,
  watch,
} from "vue";
import "@vueform/multiselect/themes/default.css";
import { useToast } from "primevue/usetoast";
import { useAppartmentStore } from "@/stores/Store";
import { useLanguageStore } from "@/stores/languageStore";
import { useI18n } from "vue-i18n";

const toast = useToast();
const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();
const projectInfo = ref({});
const modalRef = ref(null);
const iframeRef = ref(null);
const { t } = useI18n();

const location = computed(
  () =>
    `https://www.google.com/maps?q=${projectInfo.value.latitude},${projectInfo.value.longitude}&hl=en&z=14&output=embed`
);

const state = reactive({
  feature: [],
  items: [...Array(15)],
  loader: false,
  isArabic: computed(() => languageStore.isArabic),
  languageChanged: computed(() => languageStore.languageChanged),
});

const unit_video_format = () => {
  return props?.item?.unit_video?.split("?v=")[1].split("&")[0];
};

const props = defineProps({
  item: Object,
});

const getProjectByName = async (projectName) => {
  state.loader = true;
  appartmentStore.getProjectByName(projectName).subscribe(
    async (response) => {
      projectInfo.value = response.data.message.data.project;
      state.loader = false;
    },
    () => {
      toast.add({
        severity: "error",
        summary: "Blog info error",
        detail: "Failed to get property location info!",
        life: 3000,
      });
      state.loader = false;
    }
  );
};

const setPropertyFeatures = () => {
  const item = {};

  // English keys with their Arabic translations
  const translations = {
    Bedrooms: "غرف النوم",
    Bathrooms: "الحمامات",
    Areas: "المساحة",
    "Property Type": "نوع العقار",
    Status: "الحالة",
    "Central Ac": "تكييف مركزي",
    "Private Pool": "حمام سباحة خاص",
    Furnished: "مفروش",
    kitchenette: "مطبخ صغير",
    Elevator: "مصعد",
    "Swimming Pool": "حمام سباحة",
    "Fire safety System": "نظام السلامة من الحرائق",
    "Parking Spaces": "مواقف سيارات",
    "Equipped Kitchen": "مطبخ مجهز",
    "Ready Date": "تاريخ التسليم",
  };

  // Set the values
  item["Bedrooms"] = props.item.bedrooms;
  item["Bathrooms"] = props.item.bathrooms;
  item["Areas"] = `${props.item.area_sqm} m²`;
  item["Property Type"] = !state.isArabic
    ? props.item.unit_feature.split("/")[0].trim()
    : props.item.unit_feature.split("/")[1].trim();
  item["Status"] = !state.isArabic
    ? props.item.status.split("/")[0].trim()
    : props.item.status.split("/")[1].trim();

  if (props.item.reason__ar_ || props.item.reason__en_) {
    const reasonLabel = state.isArabic ? "سبب عدم التوفر" : "Unavailability Reason";
    item[reasonLabel] = state.isArabic
      ? props.item.reason__ar_
      : props.item.reason__en_;
    translations[reasonLabel] = reasonLabel;
  }
  item["Central Ac"] = props.item.central_ac
    ? state.isArabic
      ? "نعم"
      : "Yes"
    : state.isArabic
    ? "لا"
    : "No";
  item["Private Pool"] = props.item.private_pool
    ? state.isArabic
      ? "نعم"
      : "Yes"
    : state.isArabic
    ? "لا"
    : "No";
  item["Furnished"] = props.item.furnished
    ? state.isArabic
      ? "نعم"
      : "Yes"
    : state.isArabic
    ? "لا"
    : "No";
  item["kitchenette"] = props.item.kitchenette
    ? state.isArabic
      ? "نعم"
      : "Yes"
    : state.isArabic
    ? "لا"
    : "No";
  item["Elevator"] = props.item.elevator
    ? state.isArabic
      ? "نعم"
      : "Yes"
    : state.isArabic
    ? "لا"
    : "No";
  item["Swimming Pool"] = props.item.swimming_pool
    ? state.isArabic
      ? "نعم"
      : "Yes"
    : state.isArabic
    ? "لا"
    : "No";
  item["Fire safety System"] = props.item.fire_safety_system
    ? state.isArabic
      ? "نعم"
      : "Yes"
    : state.isArabic
    ? "لا"
    : "No";
  item["Parking Spaces"] = props.item.parking_spaces
    ? state.isArabic
      ? "نعم"
      : "Yes"
    : state.isArabic
    ? "لا"
    : "No";
  item["Equipped Kitchen"] = props.item.equipped_kitchen
    ? state.isArabic
      ? "نعم"
      : "Yes"
    : state.isArabic
    ? "لا"
    : "No";
  item["Ready Date"] = props.item.ready_date
    ? props.item.ready_date
    : state.isArabic
    ? "غير معروف"
    : "Unknown";

  // Clear existing features
  state.feature = [];

  // Add features with appropriate language
  Object.keys(item).forEach((key) => {
    state.feature.push({
      title: state.isArabic ? translations[key] : key,
      subtitle: item[key],
    });
  });
};

// Watch for language changes to update features
watch(
  () => state.isArabic,
  () => {
    setPropertyFeatures();
  }
);

const playButtonRef = ref(null);

const handleOverlayClick = (event) => {
  if (
    playButtonRef.value &&
    event.target !== playButtonRef.value &&
    !playButtonRef.value.contains(event.target)
  ) {
    playButtonRef.value.click();
  }
};

const stopVideo = () => {
  if (iframeRef.value) {
    const currentSrc = iframeRef.value.src;
    iframeRef.value.src = "";
    iframeRef.value.src = currentSrc;
  }
};

onMounted(() => {
  const projectName = props.item.project;
  getProjectByName(projectName);
  setPropertyFeatures();

  if (modalRef.value) {
    modalRef.value.addEventListener("hidden.bs.modal", stopVideo);
  }
});

onUnmounted(() => {
  if (modalRef.value) {
    modalRef.value.removeEventListener("hidden.bs.modal", stopVideo);
  }
});

const showImageViewer = ref(false);
const currentIndex = ref(0);
const currentImage = computed(() => props.item.photos[currentIndex.value]);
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
  }
};

const nextImage = () => {
  if (currentIndex.value < props.item.photos.length - 1) {
    currentIndex.value++;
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

// Add keyboard event listener
onMounted(() => {
  window.addEventListener("keydown", handleKeyDown);
});

onUnmounted(() => {
  window.removeEventListener("keydown", handleKeyDown);
});
</script>

<style scoped>
/* Apply gold color to block titles */
.property_block_title {
  color: #a97c41 !important; /* Use important to override potential conflicts */
}

/* Optional: Style for hover/focus if needed */
.property_block_wrap_header > a:hover .property_block_title,
.property_block_wrap_header > a:focus .property_block_title {
  /* color: darken(#a97c41, 10%); Optional darker gold on hover/focus */
  /* Keep the same color or adjust as desired */
  color: #a97c41 !important;
}

/* Add any other necessary styles */

/* Keyframes for pulse animation */
@keyframes pulse {
  0% {
    transform: scale(1);
    opacity: 1;
  }
  50% {
    transform: scale(1.1);
    opacity: 0.7;
  }
  100% {
    transform: scale(1);
    opacity: 1;
  }
}

/* Apply pulse animation to the video play button link */
.overlay_icon .bb-video-box a {
  display: inline-block; /* Needed for transform */
  animation: pulse 2s infinite ease-in-out;
}

/* Ensure icon color matches theme if needed */
.overlay_icon .bb-video-box a i {
  /* color: #a97c41; */ /* Optional: Set gold color if desired */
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
  animation: fadeIn 0.3s ease-in-out;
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
  background: rgba(169, 124, 65, 0.8);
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
  background: rgba(169, 124, 65, 1);
  transform: scale(1.1);
}

.zoom-button:disabled {
  opacity: 0.3;
  cursor: not-allowed;
  background: rgba(169, 124, 65, 0.4);
}

.close-button {
  position: absolute;
  top: 20px;
  right: 20px;
  color: white;
  cursor: pointer;
  z-index: 10000;
  transition: all 0.3s ease;
  background: rgba(169, 124, 65, 0.8);
  border: none;
  border-radius: 50%;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.close-button:hover {
  background: rgba(169, 124, 65, 1);
  transform: scale(1.1);
}

.image-navigation {
  position: absolute;
  top: 50%;
  left: 0;
  right: 0;
  transform: translateY(-50%);
  display: flex;
  justify-content: space-between;
  padding: 0 20px;
  z-index: 10000;
}

.nav-button {
  background: rgba(169, 124, 65, 0.8);
  border: 1px solid rgba(169, 124, 65, 0.2);
  color: white;
  padding: 15px 20px;
  border-radius: 50%;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.nav-button:hover:not(:disabled) {
  background: rgba(169, 124, 65, 1);
  transform: scale(1.1);
}

.nav-button:disabled {
  opacity: 0.3;
  cursor: not-allowed;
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
  scrollbar-color: #a97c41 #f1f1f1;
  background: rgba(169, 124, 65, 0.05);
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
  background: #a97c41;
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
  box-shadow: 0 0 5px rgba(169, 124, 65, 0.1);
}

.thumbnail-item:hover {
  transform: scale(1.05);
  border-color: rgba(169, 124, 65, 0.3);
}

.thumbnail-item.active {
  border-color: #a97c41;
  box-shadow: 0 0 10px rgba(169, 124, 65, 0.3);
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
  background: rgba(169, 124, 65, 0.8);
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
  background: rgba(169, 124, 65, 1);
  transform: translateY(-50%) scale(1.1);
}

.nav-arrow:disabled {
  opacity: 0.3;
  cursor: not-allowed;
  background: rgba(169, 124, 65, 0.4);
}

.nav-arrow.left {
  left: 20px;
}

.nav-arrow.right {
  right: 20px;
}

/* Touch-friendly navigation for mobile */
@media (max-width: 768px) {
  .nav-button {
    padding: 20px 25px;
  }

  .image-navigation {
    padding: 0 10px;
  }

  .thumbnail-item {
    width: 60px;
    height: 45px;
  }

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
}
</style>
