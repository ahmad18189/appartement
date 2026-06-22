<template>
  <div id="main-wrapper">
    <NavbarDark />

    <section
      class="cover-one faq-sec"
      :style="{
        background: `#eff6ff url(${bg}) no-repeat`,
        backgroundSize: 'cover',
        minHeight: '28.3vh',
      }"
    >
      <div class="container py-2">
        <div class="row">
          <div
            class="col-lg-12 col-md-12 position-relative z-1 faq-title-container text-center"
          >
            <h2
              class="ipt-title mb-3"
              style="color: white !important; font-size: 2.5rem"
            >
              {{ t("properties") }}
            </h2>
            <span
              class="ipn-subtitle"
              style="color: white !important; font-size: 1.25rem"
              >{{ t("properties_subtitle") }}</span
            >
          </div>
        </div>
      </div>
    </section>

    <section class="bg-body-secondary">
      <div class="container px-0">
        <div class="row justify-content-center">
          <div class="col-lg-12">
            <div class="rounded-3 p-3 mb-4">
              <Skeleton
                v-if="state.loading"
                width="8.5rem"
                height="1.5rem"
              ></Skeleton>

              <h4 v-if="!state.loading" class="mb-0 fs-6">
                <span
                  >{{ t("found_text") }} {{ state.propertiesCount }}
                  {{ t("results_text") }}</span
                >
              </h4>
            </div>
          </div>
        </div>
        <div class="row justify-content-center">
          <div class="col-lg-12 col-md-12 mb-4">
            <div class="item-shorting-box bg-white rounded-3 shadow-sm p-3">
              <div class="item-shorting clearfix">
                <div class="left-column pull-left">
                  <div
                    v-if="state.loading && state.sortLoader"
                    class="row g-4 align-items-center"
                  >
                    <div
                      v-for="index in Array(6)"
                      :key="index"
                      class="col-12 col-sm-4 col-md-4 col-lg-2"
                    >
                      <Skeleton width="full" height="3.5rem"></Skeleton>
                    </div>
                  </div>
                  <div
                    v-if="!state.loading || !state.sortLoader"
                    class="row g-4 align-items-center px-3"
                  >
                    <FilterModal
                      :clear="state.clear"
                      :filters="state.filters"
                      @sort="onSort"
                      @filter="onFilter"
                    />
                    <div class="col-12 col-sm-3 col-md-3 col-lg-1">
                      <button
                        :disabled="state.loading"
                        @click="getProperties(true)"
                        class="btn btn-primary w-100 d-flex align-items-center justify-content-center"
                        style="height: 3.5rem"
                      >
                        <i class="fas fa-sync-alt me-2"></i>
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div
          v-if="state.loading"
          class="row justify-content-center align-items-stretch g-4"
        >
          <div
            v-for="(item, index) in state.skeletonArray"
            :key="index"
            class="col-xl-4 col-lg-4 col-md-6 col-sm-12"
          >
            <Skeleton width="full" height="20rem"></Skeleton>
          </div>
        </div>

        <div
          v-if="!state.loading"
          class="row justify-content-center g-4 align-items-stretch"
        >
          <div class="mb-5 mt-4" v-if="state.propertyData.length == 0">
            <h5 class="text-center mt-5 fs-4">
              {{ t("no_properties_message") }}
            </h5>
            <div class="d-flex justify-content-center">
              <RouterLink to="/" class="btn btn-link fs-5">
                {{ t("home") }}
              </RouterLink>
            </div>
          </div>
          <div
            v-for="(item, index) in state.propertyData"
            :key="index"
            class="col-xl-4 col-lg-4 col-md-6 col-sm-12"
          >
            <GridLayout :item="item" :locale="locale" />
          </div>
        </div>

        <div v-if="!state.loading" class="row mt-4">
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
import { reactive, onMounted, onUnmounted, computed, watch } from "vue";
import FooterDark from "@/components/footer/footer-dark.vue";
import FooterTop from "@/components/footer/footer-top.vue";
import NavbarDark from "@/components/navbar/navbar-dark.vue";
import FilterModal from "@/components/property/filter-modal.vue";
import GridLayout from "@/components/property/grid-layout.vue";
import ScrollToTop from "@/components/scroll-to-top.vue";
import { useAppartmentStore } from "@/stores/Store";
import { useLanguageStore } from "@/stores/languageStore";

import { useToast } from "primevue/usetoast";
import { useRoute } from "vue-router";
import router from "@/router";
import { useI18n } from "vue-i18n";
import { useHead } from "@vueuse/head";
import { usePageSeo } from "@/composables/usePageSeo";
import bg from "@/assets/img/realestate.png";

const { t } = useI18n();
usePageSeo("properties", t("nav_properties"));
const { locale } = useI18n();
const toast = useToast();
const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();

const route = useRoute();

const state = reactive({
  skeletonArray: [...Array(9)],
  propertyData: [],
  propertiesCount: 0,
  page: 1,
  page_size: 9,
  total_pages: 0,
  loading: false,
  area: route.params.id,
  filters: { ...appartmentStore.filters },
  neighborhood: "",
  items: [],
  order_by: "",
  clear: false,
  sortLoader: false,
  isArabic: computed(() => languageStore.isArabic),
  bg: localStorage.getItem("cachedBg") || "",
  settings: {},
});

const onFilter = (event) => {
  if (state.loading) return;
  state.filters["area_sqm_from"] = event.data[0];
  state.filters["area_sqm_to"] = event.data[1];
  getProperties();
};

const onSort = (event) => {
  if (state.loading) return;

  if (event.type == "price") {
    if (event.data.includes("Low")) {
      state.order_by = "price asc";
    } else if (event.data.includes("High")) {
      state.order_by = "price desc";
    } else {
      state.order_by = "";
    }
  } else if (event.type == "floor") {
    state.filters["floor"] = event.data;
  } else if (event.type == "bedrooms") {
    state.filters["bedrooms"] = event.data;
  } else if (event.type == "bathrooms") {
    state.filters["bathrooms"] = event.data;
  } else if (event.type == "area_name") {
    event.data ? (state.filters["area"] = event.data) : (state.filters = {});
  } else if (event.type == "ptype") {
    state.filters["unit_feature"] = event.data;
  } else if (event.type == "location") {
    if (state.isArabic) {
      state.filters["project_name__ar_"] = event.data ? event.data : "";
    } else {
      state.filters["project_name"] = event.data ? event.data : "";
    }
  } else {
    state.filters = {};
    state.order_by = "";
  }

  if (!event.data) {
    const filters_list = Object.values(state.filters);
    let has_value = filters_list.filter((value) => value != "");
    if (has_value.length == 0) {
      state.filters = {};
      state.order_by = "";
      getProperties();
      return;
    }
  }
  getProperties();
};

const getProperties = (fromReset = false) => {
  state.clear = false;
  if (fromReset) {
    state.clear = true;
    state.filters = {};
    state.order_by = "";
    state.area = "";
    state.page = 1;
    router.push("/grid");
  }
  const filters = { ...state.filters };
  state.area ? (filters["area"] = state.area) : undefined;
  state.propertyData = [];
  state.loading = true;
  appartmentStore
    .getProperties(state.page, state.page_size, filters, state.order_by)
    .subscribe(
      (response) => {
        state.propertyData = response.data.message.data.properties;
        state.propertiesCount = response.data.message.data.total_count;
        state.total_pages = Math.ceil(state.propertiesCount / state.page_size); // Calculate total pages
        state.loading = false;
        state.sortLoader = false;
      },
      () => {
        toast.add({
          severity: "error",
          summary: "Properties error",
          detail: "Failed to get properties!",
          life: 3000,
        });
        state.sortLoader = false;
      }
    );
};

// Change page
const changePage = (page) => {
  if (page >= 1 && page <= state.total_pages) {
    window.scrollTo(0, 0);
    state.page = page;
    getProperties();
  }
};

// Generate dynamic pagination range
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

// Function to update head
const updateHead = () => {
  if (!state.settings || Object.keys(state.settings).length === 0) return;

  useHead({
    title: state.isArabic
      ? `${state.settings.website_name__ar_} - ${t("properties")}`
      : `${state.settings.website_name__en_} - ${t("properties")}`,
    meta: [
      {
        name: "description",
        content: state.isArabic
          ? state.settings.properties_description__ar_ ||
            state.settings.home_description__ar_
          : state.settings.properties_description__en_ ||
            state.settings.home_description__en_,
      },
      {
        name: "keywords",
        content: state.isArabic
          ? state.settings.property_keywords__ar_ ||
            state.settings.home_keyword__ar_
          : state.settings.property_keywords__en_ ||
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

onMounted(() => {
  state.sortLoader = true;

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
  // await appartmentStore.delay(0.5);
  getProperties();
});

onUnmounted(() => {
  appartmentStore.filters = {};
});
</script>

<style>
.p-autocomplete,
.p-autocomplete input {
  border: none !important;
  box-shadow: none !important;
  outline: none !important;
}

.cover-one {
  position: relative;
  padding: 80px 0;
}

.cover-one .container {
  position: relative;
  z-index: 2;
}

.full-search-2 {
  background: #ffffff;
  padding: 20px;
  border-radius: 8px;
}
</style>

<style scoped>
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

/* Apply gold gradient to the Home link */
.d-flex.justify-content-center .btn.btn-link.fs-5 {
  background: linear-gradient(135deg, #bfa05d 0%, #a18a50 100%);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
  display: inline-block; /* Needed for background-clip */
  transition: background 0.3s ease; /* Add transition for smoothness */
}

/* Apply brighter gold gradient on hover */
.d-flex.justify-content-center .btn.btn-link.fs-5:hover {
  background: linear-gradient(
    135deg,
    #d4af37 0%,
    #bfa05d 100%
  ); /* Brighter gradient */
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}

/* Change refresh icon color */
.btn-light i {
  color: #333 !important; /* Dark color */
}

/* Change 'Found Results' text color */
h4 span {
  color: #a38a5e; /* Darker gold color */
}
.bg-body-secondary {
  padding-top: 2rem !important;
}
</style>
