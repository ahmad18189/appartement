<template>
  <div
    class="eclip-search italian-search hero-search-radius shadow mt-3 "
    :style="
      !isMobile
        ? { width: '100%', margin: '0 auto' }
        : { paddingLeft: '0.8rem', paddingRight: '0.8rem' }
    "
  >
    <div class="hero-search-content">
      <div
        class="hero-search-title d-flex align-items-center gap-3 px-3 py-1"
        :dir="state.isArabic ? 'rtl' : 'ltr'"
      >
        <svg
          width="25"
          height="25"
          viewBox="0 0 24 24"
          fill="none"
          xmlns="http://www.w3.org/2000/svg"
        >
          <path
            d="M11 19C6.55556 19 3 15.4444 3 11C3 6.55556 6.55556 3 11 3C15.4444 3 19 6.55556 19 11C19 15.4444 15.4444 19 11 19ZM11 5C7.53333 5 5 7.53333 5 11C5 14.4667 7.53333 17 11 17C14.4667 17 17 14.4667 17 11C17 7.53333 14.4667 5 11 5Z"
            fill="#bfa05d"
          />
          <rect
            opacity="0.5"
            x="17.0365"
            y="15.1223"
            width="8.15546"
            height="2"
            rx="1"
            transform="rotate(45 17.0365 15.1223)"
            fill="#bfa05d"
          />
        </svg>
        <p class="hero-search-title-text">{{ t("find_your_unit") }}</p>
      </div>
      <div class="full-search-2 pb-2">
        <div class="row g-2">
          <div class="col-lg-4 col-md-4 col-sm-12 b-r">
            <div class="form-group w-100">
              <div class="position-relative">
                <div class="border-0">
                  <div class="form-group">
                    <div
                      :class="[
                        'position-relative border-0',
                        state.isArabic ? 'pe-5' : 'ps-5',
                      ]"
                    >
                      <Multiselect
                        v-model="state.selectedAreaName"
                        :options="state.bestLocation"
                        :placeholder="t('select_area')"
                        class="form-control px-0 bg-transparent"
                        style="
                          background-color: transparent;
                          border: 1px solid #bfa05d;
                          color: white;
                          font-size: 0.97rem !important;
                        "
                        :append-to-body="false"
                        :position="isMobile ? 'below' : 'auto'"
                        :dir="state.isArabic ? 'rtl' : 'ltr'"
                        aria-haspopup="listbox"
                        :aria-expanded="false"
                        :aria-controls="'area-listbox'"
                        :aria-label="t('select_area')"
                      />
                    </div>
                    <div
                      :class="[
                        'position-absolute top-50 translate-middle-y',
                        state.isArabic ? 'end-0 me-2' : 'start-0 ms-2',
                      ]"
                    >
                      <span class="svg-icon text-primary svg-icon-2hx">
                        <svg
                          width="25"
                          height="25"
                          viewBox="0 0 24 24"
                          fill="none"
                          xmlns="http://www.w3.org/2000/svg"
                        >
                          <path
                            opacity="0.3"
                            d="M18.0624 15.3453L13.1624 20.7453C12.5624 21.4453 11.5624 21.4453 10.9624 20.7453L6.06242 15.3453C4.56242 13.6453 3.76242 11.4453 4.06242 8.94534C4.56242 5.34534 7.46242 2.44534 11.0624 2.04534C15.8624 1.54534 19.9624 5.24534 19.9624 9.94534C20.0624 12.0453 19.2624 13.9453 18.0624 15.3453Z"
                            fill="currentColor"
                          />
                          <path
                            d="M12.0624 13.0453C13.7193 13.0453 15.0624 11.7022 15.0624 10.0453C15.0624 8.38849 13.7193 7.04535 12.0624 7.04535C10.4056 7.04535 9.06241 8.38849 9.06241 10.0453C9.06241 11.7022 10.4056 13.0453 12.0624 13.0453Z"
                            fill="currentColor"
                          />
                        </svg>
                      </span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <div class="col-lg-3 col-md-3 col-sm-12">
            <div class="form-group">
              <div
                :class="['position-relative', state.isArabic ? 'pe-5' : 'ps-5']"
              >
                <Multiselect
                  v-model="selectedPtype"
                  :options="state.ptypes"
                  :placeholder="t('form2_placeholder_type')"
                  class="form-control px-0 bg-transparent"
                  style="
                    background-color: transparent;
                    border: 1px solid #bfa05d;
                    color: white;
                    font-size: 0.97rem !important;
                  "
                  :append-to-body="false"
                  :position="isMobile ? 'below' : 'auto'"
                  :dir="state.isArabic ? 'rtl' : 'ltr'"
                  aria-haspopup="listbox"
                  :aria-expanded="false"
                  :aria-controls="'type-listbox'"
                  :aria-label="t('form2_placeholder_type')"
                />
                <div
                  :class="[
                    'position-absolute top-50 translate-middle-y',
                    state.isArabic ? 'end-0 me-2' : 'start-0 ms-2',
                  ]"
                >
                  <span class="svg-icon text-primary svg-icon-2hx">
                    <svg
                      width="25"
                      height="25"
                      viewBox="0 0 24 24"
                      fill="none"
                      xmlns="http://www.w3.org/2000/svg"
                    >
                      <path
                        opacity="0.3"
                        d="M3 13H10V3H3V13ZM14 13H21V3H14V13Z"
                        fill="currentColor"
                      />
                      <path
                        d="M9 19H15V14H9V19ZM2 21H22V13H2V21ZM3 19V15H7V19H3ZM17 19V15H21V19H17Z"
                        fill="currentColor"
                      />
                    </svg>
                  </span>
                </div>
              </div>
            </div>
          </div>

          <div class="col-lg-3 col-md-3 col-sm-12">
            <div class="form-group">
              <div
                :class="['position-relative', state.isArabic ? 'pe-5' : 'ps-5']"
              >
                <Multiselect
                  v-model="selectedLocation"
                  :options="state.location"
                  :placeholder="t('form2_placeholder_project')"
                  class="form-control px-0 bg-transparent"
                  style="
                    background-color: transparent;
                    border: 1px solid #bfa05d;
                    color: white;
                    font-size: 0.97rem !important;
                  "
                  :append-to-body="false"
                  :position="isMobile ? 'below' : 'auto'"
                  :dir="state.isArabic ? 'rtl' : 'ltr'"
                  aria-haspopup="listbox"
                  :aria-expanded="false"
                  :aria-controls="'project-listbox'"
                  :aria-label="t('form2_placeholder_project')"
                />
                <div
                  :class="[
                    'position-absolute top-50 translate-middle-y',
                    state.isArabic ? 'end-0 me-2' : 'start-0 ms-2',
                  ]"
                >
                  <span class="svg-icon svg-icon-2hx">
                    <svg
                      width="25"
                      height="25"
                      viewBox="0 0 24 24"
                      fill="none"
                      xmlns="http://www.w3.org/2000/svg"
                    >
                      <path
                        d="M11 19C6.55556 19 3 15.4444 3 11C3 6.55556 6.55556 3 11 3C15.4444 3 19 6.55556 19 11C19 15.4444 15.4444 19 11 19ZM11 5C7.53333 5 5 7.53333 5 11C5 14.4667 7.53333 17 11 17C14.4667 17 17 14.4667 17 11C17 7.53333 14.4667 5 11 5Z"
                        fill="#bfa05d"
                      />
                      <rect
                        opacity="0.5"
                        x="17.0365"
                        y="15.1223"
                        width="8.15546"
                        height="2"
                        rx="1"
                        transform="rotate(45 17.0365 15.1223)"
                        fill="#bfa05d"
                      />
                    </svg>
                  </span>
                </div>
              </div>
            </div>
          </div>
          <div class="col-lg-2 col-md-2 col-sm-12">
            <div
              class="form-group"
              :class="{
                'ms-5': isMobile && !state.isArabic,
                'mx-3': !isMobile,
                'me-5': isMobile && state.isArabic,
              }"
            >
              <button
                @click="finallSearch"
                type="button"
                class="btn btn-primary fw-medium full-width"
                style="color: white !important"
                :aria-label="t('search_button')"
              >
                {{ t("search_button") }}
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import Multiselect from "@vueform/multiselect";
import "@vueform/multiselect/themes/default.css";
import {
  onMounted,
  ref,
  computed,
  reactive,
  watch,
  onBeforeUnmount,
} from "vue";
import { useAppartmentStore } from "@/stores/Store";
import { useLanguageStore } from "@/stores/languageStore";
import { useToast } from "primevue/usetoast";
import { useRouter } from "vue-router";
import { useI18n } from "vue-i18n";

const { t } = useI18n();
const toast = useToast();
const appartmentStore = useAppartmentStore();
const router = useRouter();
const languageStore = useLanguageStore();

const state = reactive({
  loader: false,
  location: [],
  ptypes: [],
  isArabic: computed(() => languageStore.isArabic),
  languageChanged: computed(() => languageStore.languageChanged),
  selectedArea: [100, 1000],
  defailtAreaSliderValue: [100, 1000],
  selectedAreaName: "",
  bestLocation: [],
  bestLocationNames: [],
});

const selectedLocation = ref();
const selectedPtype = ref();

// const Neighborhood = ref(null);
// const items = ref([]);

const isMobile = ref(false);

const checkScreenSize = () => {
  const wasMobile = isMobile.value;
  isMobile.value = window.innerWidth < 760;

  // If there was a transition between mobile/desktop, update multiselects
  if (wasMobile !== isMobile.value) {
    updateMultiselects();
  }
};

// Add watcher for language changes
watch(
  () => state.languageChanged,
  async () => {
    await getUnitTypes();
    await getProjects();
    await getAreas();
  }
);

const getProjects = async () => {
  appartmentStore.getAllProjects().subscribe(
    async (response) => {
      state.location = response.data.message.data.projects.map((project) => {
        if (!state.isArabic) {
          return project.project_name;
        } else {
          return project.project_name__ar_;
        }
      });
    },
    () => {
      toast.add({
        severity: "error",
        summary: "Projects error",
        detail: "Failed to get Projects!",
        life: 3000,
      });
    }
  );
};

const getAreas = async () => {
  state.loader = true;
  appartmentStore.getAreas(undefined, undefined, true).subscribe(
    async (response) => {
      state.bestLocation = response.data.message.data.areas.map((area) => {
        return !state.isArabic ? area.area_name__en_ : area.area_name__ar_;
      });
      state.bestLocationNames = response.data.message.data.areas.map((area) => {
        return {
          name: area.name,
          value: !state.isArabic ? area.area_name__en_ : area.area_name__ar_,
        };
      });
      state.loader = false;
    },
    () => {
      state.loader = false;
    }
  );
};

const getUnitTypes = async () => {
  appartmentStore.getUnitTyes().subscribe(
    async (response) => {
      state.ptypes = response.data.message.data.unit_types.map((unit) =>
        !state.isArabic ? unit.split("/")[0].trim() : unit.split("/")[1].trim()
      );
    },
    () => {
      toast.add({
        severity: "error",
        summary: "Unit Types error",
        detail: "Failed to get Unit Types!",
        life: 3000,
      });
    }
  );
};

const finallSearch = () => {
  if (state.selectedAreaName || selectedPtype.value || selectedLocation.value) {
    if (selectedPtype.value) {
      appartmentStore.filters["unit_feature"] = selectedPtype.value;
    }
    if (state.selectedAreaName) {
      const filterdAreaName = state.bestLocationNames.find(
        (area) => area.value == state.selectedAreaName
      );

      appartmentStore.filters["area"] = filterdAreaName.name;
    }
    if (selectedLocation.value) {
      !state.isArabic
        ? (appartmentStore.filters["project_name"] = selectedLocation.value)
        : (appartmentStore.filters["project_name__ar_"] =
            selectedLocation.value);
    }
  }

  router.push("/grid");
};

// Add this function to force Multiselect redraw when necessary
const updateMultiselects = () => {
  // Force a redraw on resize by triggering a state change
  if (selectedPtype.value) {
    const temp = selectedPtype.value;
    selectedPtype.value = null;
    setTimeout(() => {
      selectedPtype.value = temp;
    }, 10);
  }

  if (selectedLocation.value) {
    const temp = selectedLocation.value;
    selectedLocation.value = null;
    setTimeout(() => {
      selectedLocation.value = temp;
    }, 10);
  }
};

onMounted(async () => {
  await getProjects();
  await getUnitTypes();
  await getAreas();
  checkScreenSize();
  window.addEventListener("resize", checkScreenSize);
});

// Clean up the event listener when the component is unmounted
onBeforeUnmount(() => {
  window.removeEventListener("resize", checkScreenSize);
});
</script>

<style scoped>
.slider-label {
  position: relative;
  top: 15px;
}

/* Lighter gold theme for active/focused multiselect border */
:deep(.multiselect.is-active) {
  border-color: #b99f6e;
  box-shadow: 0 0 0 0.25rem rgba(185, 159, 110, 0.25);
}

/* Style for the currently selected option */
:deep(.multiselect-option.is-selected) {
  background-color: #b99f6e !important;
  color: white !important;
}
:deep(.multiselect-option.is-selected.is-pointed) {
  background-color: #a97c41 !important;
  color: white !important;
}
.p-autocomplete,
.p-autocomplete input {
  border: none !important;
  box-shadow: none !important;
  outline: none !important;
}

/* Remove border and focus shadow from AutoComplete input */
:deep(.p-autocomplete .p-inputtext) {
  border: none !important;
  box-shadow: none !important;
  outline: none !important; /* Extra measure */
}

/* AutoComplete dropdown styling */
:deep(.p-autocomplete-panel) {
  border: 1px solid rgba(185, 159, 110, 0.3) !important;
  border-radius: 6px !important;
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.12) !important;
  overflow: hidden !important;
  margin-top: 5px !important;
}

:deep(.p-autocomplete-items) {
  padding: 0.5rem 0 !important;
}

:deep(.p-autocomplete-item) {
  padding: 0.75rem 1.25rem !important;
  color: #495057 !important;
  transition: all 0.2s ease !important;
  cursor: pointer !important;
}

:deep(.p-autocomplete-item:hover) {
  background-color: rgba(185, 159, 110, 0.1) !important;
}

:deep(.p-autocomplete-item.p-highlight) {
  background-color: #b99f6e !important;
  color: white !important;
}

:deep(.p-autocomplete-empty-message) {
  padding: 0.75rem 1.25rem !important;
  color: #6c757d !important;
  font-style: italic !important;
}

/* Multiselect styling */
:deep(.multiselect.is-active) {
  border-color: #b99f6e;
  box-shadow: 0 0 0 0.25rem rgba(185, 159, 110, 0.25);
}

/* Style for the currently selected option */
:deep(.multiselect-option.is-selected) {
  background-color: #b99f6e !important;
  color: white !important;
}

:deep(.multiselect-option.is-selected.is-pointed) {
  background-color: #a97c41 !important;
  color: white !important;
}

/* Fix for multiselect dropdown visibility */
:deep(.multiselect-dropdown) {
  z-index: 9999 !important;
}

/* Custom scrollbar styling for dropdown menus */
:deep(.multiselect-options::-webkit-scrollbar) {
  width: 6px;
}

:deep(.multiselect-options::-webkit-scrollbar-track) {
  background: #f1f1f1;
  border-radius: 3px;
}

:deep(.multiselect-options::-webkit-scrollbar-thumb) {
  background: #b99f6e;
  border-radius: 3px;
}

:deep(.multiselect-options::-webkit-scrollbar-thumb:hover) {
  background: #a97c41;
}

/* Hide default scrollbar for Firefox */
:deep(.multiselect-options) {
  scrollbar-width: thin;
  scrollbar-color: #b99f6e #f1f1f1;
}

/* Fix for double scrollbar issue */
:deep(.multiselect-dropdown) {
  overflow: hidden !important;
}

:deep(.multiselect-options) {
  max-height: 600px !important;
  overflow-y: auto !important;
  /* Prevent horizontal scrollbar */
  overflow-x: hidden !important;
}

/* Ensure parent containers don't clip the dropdown */
.form-group,
.position-relative {
  overflow: visible !important;
}

/* Ensure the dropdown is visible */
body .multiselect-dropdown {
  position: absolute !important;
  z-index: 9999 !important;
}

/* Fix any potential transform issues */
:deep(.multiselect-wrapper) {
  transform: none !important;
}
/* RTL specific styles */
:deep([dir="rtl"] .multiselect-placeholder) {
  text-align: right;
}

:deep([dir="rtl"] .multiselect-tags) {
  padding-right: 0.8rem;
  padding-left: 3.5rem;
}

:deep([dir="rtl"] .multiselect-caret) {
  right: auto;
  left: 1.2rem;
}

:deep([dir="rtl"] .multiselect-option) {
  text-align: right;
}

:deep([dir="rtl"] .multiselect-single-label) {
  padding-right: 0.8rem;
  text-align: right;
}

/* Fix spacing between cancel button and dropdown button in RTL mode */
:deep([dir="rtl"] .multiselect-clear) {
  right: auto;
  left: 1.1rem;
}

:deep([dir="rtl"] .multiselect-tags-search) {
  padding-right: 0.8rem;
  margin-right: 0;
}

:deep([dir="rtl"] .multiselect-tag) {
  margin-right: 0;
  margin-left: 0.3rem;
  padding-right: 0.5rem;
  padding-left: 1.75rem;
}

:deep([dir="rtl"] .multiselect-tag-remove) {
  right: auto;
  left: 0.5rem;
}

/* Change font size for dropdown options */
:deep(.multiselect-option) {
  font-size: 0.9rem; /* Adjust the size as needed */
  color: white !important;
}

/* Change font size for the selected item */
:deep(.multiselect-single-label) {
  font-size: 0.9rem; /* Adjust the size as needed */
}

/* Transparent black background and gold text for the search container */
.full-search-2 {
  background-color: #363636 !important;
  color: #bfa05d !important;
  box-shadow: 0 0 10px 0 rgba(0, 0, 0, 0.7) !important;
  border-top-left-radius: 0px !important;
  border-top-right-radius: 0px !important;
}

/* Gold border for input wrappers */
.form-group.borders.border-start {
  border-inline-start: 1px solid #bfa05d !important;
}

/* Gold color for icons inside the form */
:deep(.svg-icon) {
  color: #bfa05d !important;
}

/* Gold placeholder and input text color */
:deep(.multiselect-placeholder),
:deep(.multiselect-single-label),
:deep(.multiselect-single-label-text),
:deep(.p-autocomplete .p-inputtext) {
  color: white !important;
}

/* Gold gradient for the search button */
.btn.btn-primary.full-width {
  background: linear-gradient(135deg, #bfa05d 0%, #a97c41 100%) !important;
  border: none !important;
  color: white !important;
}

.hero-search-title {
  background-color: rgba(0, 0, 0, 0.6);
  border-top-left-radius: 15px;
  border-top-right-radius: 15px;
  box-shadow: 0 0 10px 0 rgba(0, 0, 0, 0.7) !important;
}
.hero-search-title-text {
  color: #a97c41 !important;
  font-size: 1.25rem !important;
}

/* Ensure the displayed selected value text is white */
:deep(.multiselect__single) {
  color: white !important;
}

/* Force all text in the closed multiselect control to white */
:deep(.multiselect) {
  color: white !important;
}

/* Change cancel button hover color to gold */
:deep(.multiselect-clear:hover .multiselect-clear-icon) {
  background-color: #bfa05d !important;
}

/* Force clear-icon default and hover colors to gold */
:deep(.multiselect) {
  --ms-clear-color: #bfa05d !important;
  --ms-clear-color-hover: #bfa05d !important;
}
:deep(.multiselect-clear-icon) {
  background-color: #bfa05d !important;
}

/* Set max height for the dropdown menu container */
:deep(.multiselect-dropdown) {
  max-height: 230px;
  padding-top: 0.2rem;
  padding-bottom: 0.2rem;
}

.eclip-search {
  opacity: 0.96;
}

@media (min-width: 997px) {
  .eclip-search {
    width: 88% !important;
  }
}

@media (max-width: 740px) {
  .eclip-search {
    position: relative;
    top: 7rem;
  }
}
</style>
