<template>
  <div
    class="property-listing card rounded-3"
    :class="border ? 'border' : 'border-0'"
  >
    <div class="listing-img-wrapper p-3">
      <div class="list-img-slide position-relative">
        <div class="position-absolute top-0 left-0 ms-3 mt-3 z-1"></div>
        <div class="rounded-3 overflow-hidden mb-0 slick-slider">
          <div v-for="(el, index) in item.photos" :key="index">
            <router-link
              :to="{ name: 'singleProperty', params: { id: item?.name } }"
              ><img
                :src="appartmentStore.imageFormat(el.media)"
                class="img-fluid"
                alt="property image"
                :style="{ height: height }"
            /></router-link>
          </div>
        </div>
      </div>
    </div>
    <div class="listing-caption-wrapper px-3">
      <div class="listing-detail-wrapper">
        <div class="listing-short-detail-wrap">
          <div class="listing-short-detail">
            <div class="d-flex align-items-center">
              <span
                v-if="item.type.includes('Rent')"
                class="label bg-light-danger text-danger prt-type me-2 mx-2 fs-6"
                >{{ t("property_for_rent") }}</span
              >
              <span
                v-if="item.type.includes('Sell')"
                class="label bg-light-success text-success prt-type me-2 mx-2 fs-6"
                >{{ t("property_for_sell") }}</span
              >
              <span
                class="label bg-light-purple text-purple property-cats fs-6"
                >{{ propertyTypeFormat(item.unit_feature) }}</span
              >
            </div>
            <div class="d-flex justify-content-between align-items-start flex-wrap gap-2">
              <h4 class="listing-name fw-semibold fs-5 mb-2 mt-3">
                <router-link
                  :to="{ name: 'singleProperty', params: { id: item?.name } }"
                  >{{
                    !state.isArabic ? item.title__en_ : item.title__ar_
                  }}</router-link
                >
              </h4>
            </div>
            <router-link
              v-if="item.project_name || item.project_name__ar_"
              :to="`/project/${item.project}`"
              class="unit-project-name d-inline-flex align-items-center mb-2 text-decoration-none"
            >
              <i class="fa-solid fa-building me-2"></i>
              <span class="unit-project-label">{{ t("unit_project") }}:</span>
              <span class="unit-project-value ms-1">{{
                !state.isArabic ? item.project_name : item.project_name__ar_
              }}</span>
            </router-link>

            <div
              class="prt-location text-muted-2 d-flex align-items-center mt-1"
            >
              <span class="svg-icon svg-icon-2hx"
                ><img :src="map" alt="map icon" class="me-1" /></span
              >{{ !state.isArabic ? item.address__en_ : item.location__ar_ }}
            </div>
          </div>
        </div>
      </div>
      <div class="price-features-wrapper">
        <div
          class="list-fx-features d-flex align-items-center justify-content-between"
        >
          <div class="listing-card d-flex align-items-center">
            <div class="square--25 text-muted-2 fs-sm circle gray-simple me-1">
              <i class="fa-solid fa-building-shield fs-xs"></i>
            </div>
            <span class="text-muted-2 fs-sm mx-1">{{ item.floor }}</span>
          </div>
          <div class="listing-card d-flex align-items-center">
            <div class="square--25 text-muted-2 fs-sm circle gray-simple me-1">
              <i class="fa-solid fa-bed fs-xs"></i>
            </div>
            <span class="text-muted-2 fs-sm mx-1">{{
              item.bedrooms ? item.bedrooms : 0
            }}</span>
          </div>
          <div class="listing-card d-flex align-items-center">
            <div class="square--25 text-muted-2 fs-sm circle gray-simple me-1">
              <i class="fa-solid fa-clone fs-xs"></i>
            </div>
            <span class="text-muted-2 fs-sm mx-1">{{ item.area_sqm }}</span>
          </div>
        </div>
      </div>
      <div
        class="listing-detail-footer d-flex align-items-center justify-content-between py-4"
      >
        <div class="listing-short-detail-flex">
          <div class="listing-card-info-price m-0">
            {{ formatPropertyPrice(item, appartmentStore, state.isArabic, t) }}
          </div>
        </div>
        <div class="footer-flex">
          <router-link
            :to="{ name: 'singleProperty', params: { id: item?.name } }"
            class="prt-view"
            :aria-label="'View details for ' + (item?.title || 'this property')"
          >
            <span class="svg-icon svg-icon-2hx">
              <svg
                width="24"
                height="24"
                viewBox="0 0 24 24"
                fill="none"
                xmlns="http://www.w3.org/2000/svg"
                aria-hidden="true"
              >
                <path
                  d="M15.43 8.56949L10.744 15.1395C10.6422 15.282 10.5804 15.4492 10.5651 15.6236C10.5498 15.7981 10.5815 15.9734 10.657 16.1315L13.194 21.4425C13.2737 21.6097 13.3991 21.751 13.5557 21.8499C13.7123 21.9488 13.8938 22.0014 14.079 22.0015H14.117C14.3087 21.9941 14.4941 21.9307 14.6502 21.8191C14.8062 21.7075 14.9261 21.5526 14.995 21.3735L21.933 3.33649C22.0011 3.15918 22.0164 2.96594 21.977 2.78013C21.9376 2.59432 21.8452 2.4239 21.711 2.28949L15.43 8.56949Z"
                />
                <path
                  opacity="0.3"
                  d="M20.664 2.06648L2.62602 9.00148C2.44768 9.07085 2.29348 9.19082 2.1824 9.34663C2.07131 9.50244 2.00818 9.68731 2.00074 9.87853C1.99331 10.0697 2.04189 10.259 2.14054 10.4229C2.23919 10.5869 2.38359 10.7185 2.55601 10.8015L7.86601 13.3365C8.02383 13.4126 8.19925 13.4448 8.37382 13.4297C8.54839 13.4145 8.71565 13.3526 8.85801 13.2505L15.43 8.56548L21.711 2.28448C21.5762 2.15096 21.4055 2.05932 21.2198 2.02064C21.034 1.98196 20.8409 1.99788 20.664 2.06648Z"
                />
              </svg>
            </span>
            <span class="visually-hidden">View details</span>
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import {
  defineProps,
  onMounted,
  ref,
  nextTick,
  watch,
  computed,
  reactive,
} from "vue";
import map from "@/assets/img/svg/map-1.svg";
import { useI18n } from "vue-i18n";
import { formatPropertyPrice } from "@/utils/property";

import $ from "jquery";
import "slick-carousel";
import "slick-carousel/slick/slick.css";
import "slick-carousel/slick/slick-theme.css";
import { useAppartmentStore } from "@/stores/Store";
import { useLanguageStore } from "@/stores/languageStore";
const { t } = useI18n();

const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();

const state = reactive({
  isArabic: computed(() => languageStore.isArabic),
  languageChanged: computed(() => languageStore.languageChanged),
});

const props = defineProps({
  item: { type: Object, required: true },
  height: String,
  border: Boolean,
  locale: String,
});

const initialized = ref(false);

const propertyTypeFormat = (title) => {
  const splitedTitle = title?.split("/");
  if (splitedTitle?.length >= 1) {
    return !state.isArabic ? splitedTitle[0].trim() : splitedTitle[1].trim();
  }
  return title;
};

const initializeSlickSlider = () => {
  nextTick(() => {
    const slider = $(".slick-slider");
    try {
      if (slider.length > 0) {
        if (slider.hasClass("slick-initialized")) {
          slider.slick("unslick");
        }
        slider.slick({
          dots: true,
          infinite: true,
          speed: 300,
          slidesToShow: 1,
          slidesToScroll: 1,
          autoplay: true,
          autoplaySpeed: 2000,
          rtl: props.locale === "ar",
        });
      } else {
        // console.error("Slick Slider element not found!");
      }
    } catch (error) {
      // console.error("Error initializing Slick Slider:", error);
    }
  });
};

onMounted(() => {
  if (!initialized.value) {
    initialized.value = true;
    initializeSlickSlider();
  }
});

// Watch for locale changes and re-initialize slider
watch(
  () => props.locale,
  (newLocale, oldLocale) => {
    if (newLocale !== oldLocale) {
      // Ensure the slider DOM element is ready if needed (nextTick might be redundant here but safe)
      nextTick(() => {
        initializeSlickSlider();
      });
    }
  }
);
</script>

<style scoped>
.image-syle {
  height: 600px !important;
  max-height: 600px !important;
}
.slick-slider {
  height: 16.5rem;
}

/* Property Category Badge */
.property-cats.label {
  background-color: #bfa05d !important; /* Override utility class */
  color: white !important; /* Override utility class */
}

/* View Details Arrow Icon */
.prt-view .svg-icon svg path {
  fill: #bfa05d !important; /* Change fill color of SVG paths */
}

.prt-view .svg-icon {
  /* color: #bfa05d !important; */ /* Remove color, use fill above */
  background-color: rgba(191, 160, 93, 0.1); /* Subtle gold background */
  padding: 8px;
  border-radius: 50%;
  transition: all 0.3s ease;
  display: inline-flex; /* Align SVG properly */
  align-items: center; /* Align SVG properly */
  justify-content: center; /* Align SVG properly */
}

.prt-view .svg-icon:hover {
  background-color: rgba(191, 160, 93, 0.2); /* Slightly darker on hover */
  transform: scale(1.1);
}

/* Price Text Color - Now Darker Gradient */
.listing-card-info-price {
  /* color: #bfa05d !important; */ /* Fallback color */
  /* background: linear-gradient(135deg, #D4AF37 0%, #bfa05d 100%); */ /* Previous gradient */
  background: linear-gradient(
    135deg,
    #bfa05d 0%,
    #a18a50 100%
  ); /* Darker gradient */
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
  font-weight: bold; /* Make price stand out more */
}

/* Property Title Color - Now Darker Gradient */
h4.listing-name a {
  /* color: #bfa05d !important; */ /* Fallback color */
  /* background: linear-gradient(135deg, #D4AF37 0%, #bfa05d 100%); */ /* Previous gradient */
  background: linear-gradient(
    135deg,
    #bfa05d 0%,
    #a18a50 100%
  ); /* Darker gradient */
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
  display: inline; /* Ensure background clip works correctly */
}

/* Optional: Style Date badge if it were part of this component 
   (Assuming a similar structure) */
/*
.listing-short-detail .label.date-badge {
  background-color: #bfa05d !important; 
  color: white !important; 
}
*/

/* Apply gold gradient to property title H4 */
.listing-short-detail h4 a {
  background: linear-gradient(135deg, #bfa05d 0%, #a18a50 100%);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
  display: inline; /* Adjust display if needed */
}

.unit-project-name {
  color: #5c5c5c;
  font-size: 0.95rem;
  font-weight: 500;
}

.unit-project-name:hover {
  color: #bfa05d;
}

.unit-project-label {
  color: #888;
  font-weight: 400;
}

.unit-project-value {
  color: #333;
  font-weight: 600;
}

/* Apply gold gradient to property price H6 */
.listing-short-detail-flex h6 {
  background: linear-gradient(135deg, #bfa05d 0%, #a18a50 100%);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
  display: inline-block; /* Ensure block or inline-block for bg clip */
}
</style>
