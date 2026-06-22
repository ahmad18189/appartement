<template>
  <div id="main-wrapper">
    <NavbarDark />
    <Skeleton v-if="loader" width="full" height="20rem"></Skeleton>
    <BannerOne
      v-if="!loader && propertyData"
      :item="propertyData"
      :locale="locale"
    />

    <section class="gray-simple">
      <div class="container">
        <div class="row">
          <div class="col-lg-8 col-md-12 col-sm-12">
            <div class="property_block_wrap style-2 p-4">
              <div class="prt-detail-title-desc">
                <Skeleton
                  v-if="loader"
                  width="4.5rem"
                  height="1.7rem"
                ></Skeleton>
                <span
                  v-if="
                    !loader &&
                    propertyData &&
                    propertyData.type.includes('Sell')
                  "
                  class="label text-light bg-success logo-color"
                  >{{ t("property_for_sell") }}</span
                >
                <span
                  class="label text-light bg-danger logo-color"
                  v-if="
                    !loader &&
                    propertyData &&
                    propertyData.type.includes('Rent')
                  "
                  >{{ t("property_for_rent") }}</span
                >
                <h3 class="mt-3">
                  <Skeleton
                    v-if="loader"
                    width="full"
                    height="1.7rem"
                  ></Skeleton
                  ><span v-if="!loader && propertyData?.title__en_">{{
                    !state.isArabic
                      ? propertyData?.title__en_
                      : propertyData?.title__ar_
                  }}</span>
                </h3>
                <router-link
                  v-if="!loader && (propertyData?.project_name || propertyData?.project_name__ar_)"
                  :to="`/project/${propertyData.project}`"
                  class="unit-project-name d-inline-flex align-items-center mt-2 mb-1 text-decoration-none"
                >
                  <i class="fa-solid fa-building me-2"></i>
                  <span class="unit-project-label">{{ t("unit_project") }}:</span>
                  <span class="unit-project-value ms-1">{{
                    !state.isArabic
                      ? propertyData?.project_name
                      : propertyData?.project_name__ar_
                  }}</span>
                </router-link>
                <Skeleton
                  v-if="loader"
                  class="my-3"
                  width="40%"
                  height="1.7rem"
                ></Skeleton>
                <span v-if="!loader && propertyData?.address__en_"
                  ><i class="fa-solid fa-location-dot"></i>
                  {{
                    !state.isArabic
                      ? propertyData?.address__en_
                      : propertyData?.location__ar_
                  }}</span
                >
                <Skeleton v-if="loader" width="40%" height="1.7rem"></Skeleton>
                <h3
                  v-if="!loader && propertyData"
                  class="prt-price-fix text-primary mt-2"
                >
                  {{ formatPropertyPrice(propertyData, appartmentStore, state.isArabic, t) }}
                </h3>
                <Skeleton
                  v-if="loader"
                  class="mt-4"
                  width="full"
                  height="1.7rem"
                ></Skeleton>
                <div v-if="!loader && propertyData" class="list-fx-features">
                  <div class="listing-card-info-icon">
                    <div class="inc-fleat-icon me-1 mx-2">
                      <img :src="bed" width="13" alt="bed icon" />
                    </div>
                    <span
                      >{{ propertyData?.bedrooms }}&nbsp;{{
                        t("beds_label")
                      }}</span
                    >
                  </div>
                  <div class="listing-card-info-icon">
                    <div class="inc-fleat-icon me-1 mx-2">
                      <img :src="bathtub" width="13" alt="bathroom icon" />
                    </div>
                    <span
                      >{{ propertyData?.bathrooms }}&nbsp;{{
                        t("bath_label")
                      }}</span
                    >
                  </div>
                  <div class="listing-card-info-icon">
                    <div class="inc-fleat-icon me-1 mx-2">
                      <img :src="move" width="13" alt="move icon" />
                    </div>
                    {{ propertyData?.area_sqm }}&nbsp;{{ t("area_unit_sqm") }}
                  </div>
                </div>
              </div>
            </div>
            <div v-if="loader">
              <Skeleton class="mt-4" width="full" height="10rem"></Skeleton>
              <Skeleton class="mt-4" width="full" height="10rem"></Skeleton>
              <Skeleton
                v-for="(item, index) in skeletonRange"
                :key="index"
                class="mt-4"
                width="full"
                height="3rem"
              ></Skeleton>
            </div>

            <PropertyDetail
              v-if="!loader && propertyData"
              :item="propertyData"
            />
          </div>

          <div class="col-lg-4 col-md-12 col-sm-12">
            <DetailSidebar @navigate="navigate" />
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
import bed from "@/assets/img/bed.svg";
import bathtub from "@/assets/img/bathtub.svg";
import move from "@/assets/img/move.svg";

import BannerOne from "@/components/banner-one.vue";
import NavbarDark from "@/components/navbar/navbar-dark.vue";
import DetailSidebar from "@/components/property/detail-sidebar.vue";
import FooterTop from "@/components/footer/footer-top.vue";
import FooterDark from "@/components/footer/footer-dark.vue";
import ScrollToTop from "@/components/scroll-to-top.vue";
import PropertyDetail from "@/components/property/property-detail.vue";
import { useToast } from "primevue/usetoast";
import { ref, onMounted, reactive, computed, watch } from "vue";
import { useAppartmentStore } from "@/stores/Store";
import { useLanguageStore } from "@/stores/languageStore";
import { useI18n } from "vue-i18n";
import { useHead } from "@vueuse/head";
import { formatPropertyPrice } from "@/utils/property";

const toast = useToast();

const languageStore = useLanguageStore();
const appartmentStore = useAppartmentStore();

const state = reactive({
  isArabic: computed(() => languageStore.isArabic),
  languageChanged: computed(() => languageStore.languageChanged),
  settings: computed(() => appartmentStore.settings || {}),
});

const { locale, t } = useI18n();

const propertyData = ref();
const skeletonRange = [1, 2, 3, 4, 5];
const route = useRoute();
const loader = ref(false);

// Function to update head
const updateHead = () => {
  if (!propertyData.value) return;

  useHead({
    title: state.isArabic
      ? `${state.settings.website_name__ar_ || ""} - ${
          propertyData.value?.title__ar_ || ""
        }`
      : `${state.settings.website_name__en_ || ""} - ${
          propertyData.value?.title__en_ || ""
        }`,
    meta: [
      {
        name: "description",
        content: state.isArabic
          ? propertyData.value?.description__ar_ ||
            state.settings.properties_description__ar_ ||
            ""
          : propertyData.value?.description__en_ ||
            state.settings.properties_description__en_ ||
            "",
      },
      {
        name: "keywords",
        content: state.isArabic
          ? state.settings.property_keywords__ar_ ||
            state.settings.home_keyword__ar_ ||
            ""
          : state.settings.property_keywords__en_ ||
            state.settings.home_keyword__en_ ||
            "",
      },
    ],
  });
};

const getPropertyByName = async (propertyName) => {
  loader.value = true;
  appartmentStore.getPropertyByName(propertyName).subscribe(
    (response) => {
      propertyData.value = response.data.message.data.property;
      updateHead();
      loader.value = false;
    },
    () => {
      toast.add({
        severity: "error",
        summary: "Blog info error",
        detail: "Failed to get property info!",
        life: 3000,
      });
      loader.value = false;
    }
  );
};

// Watch for changes in property data or language to update head
watch(
  () => propertyData.value,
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

const navigate = async (name) => {
  window.scrollTo(0, 0);
  await getPropertyByName(name);
};

onMounted(async () => {
  await getPropertyByName(route.params.id);
});
</script>

<style scoped>
/* Apply gold color to Property Title H3 */
h3 {
  color: #a97c41; /* Match price color */
}

.unit-project-name {
  color: #5c5c5c;
  font-size: 1rem;
  font-weight: 500;
}

.unit-project-name:hover {
  color: #a97c41;
}

.unit-project-label {
  color: #888;
}

.unit-project-value {
  color: #333;
  font-weight: 600;
}

/* Apply gold color specifically to the price H3 */
h3.prt-price-fix {
  color: #a97c41 !important; /* Override potential conflicts like .text-primary */
}

/* Apply gold color to the property address span */
.property-address {
  color: #a97c41;
}

/* ... existing styles ... */
.logo-color {
  color: white !important;
}
</style>
