<template>
  <div class="col-12 col-sm-4 col-md-4 col-lg-2">
    <Multiselect
      v-model="selectedAreaName"
      :options="state.bestLocation"
      @input="onClose($event, 'area_name')"
      :placeholder="t('select_area')"
      class="form-control px-0"
      :dir="state.isArabic ? 'rtl' : 'ltr'"
    />
  </div>
  <div class="col-12 col-sm-4 col-md-4 col-lg-2">
    <Multiselect
      v-model="selectedLocation"
      :options="state.location"
      @input="onClose($event, 'location')"
      :placeholder="t('form2_placeholder_project')"
      class="form-control px-0"
      :dir="state.isArabic ? 'rtl' : 'ltr'"
    />
  </div>
  <div class="col-12 col-sm-4 col-md-4 col-lg-2">
    <Multiselect
      v-model="selectedPtype"
      :options="state.ptypes"
      @input="onClose($event, 'ptype')"
      :placeholder="t('select_property_type')"
      class="form-control px-0"
      :dir="state.isArabic ? 'rtl' : 'ltr'"
    />
  </div>

  <div class="col-12 col-sm-4 col-md-4 col-lg-2">
    <Multiselect
      v-model="selectedBedrooms"
      :options="bedroomsOptions"
      @input="onClose($event, 'bedrooms')"
      :placeholder="t('filter_bedrooms')"
      class="form-control px-0"
      :dir="state.isArabic ? 'rtl' : 'ltr'"
    />
  </div>
  <div class="col-12 col-sm-4 col-md-4 col-lg-2">
    <Multiselect
      v-model="selectedBathrooms"
      :options="bathroomsOptions"
      @input="onClose($event, 'bathrooms')"
      :placeholder="t('filter_bathrooms')"
      class="form-control px-0"
      :dir="state.isArabic ? 'rtl' : 'ltr'"
    />
  </div>

  <div class="col-12 col-sm-4 col-md-4 col-lg-2">
    <Multiselect
      v-model="selectedFloor"
      :options="floorOptions"
      @input="onClose($event, 'floor')"
      :placeholder="t('filter_floor')"
      class="form-control px-0"
      :dir="state.isArabic ? 'rtl' : 'ltr'"
    />
  </div>
  <div class="col-12 col-sm-4 col-md-4 col-lg-2">
    <Multiselect
      v-model="selected"
      :options="shorty"
      @input="onClose($event, 'price')"
      :placeholder="t('filter_price')"
      class="form-control px-0"
      :dir="state.isArabic ? 'rtl' : 'ltr'"
    />
  </div>
  <div class="col-12 col-sm-5 col-md-5 col-lg-3">
    <div class="mt-2">
      <AreaSlider
        @update:modelValue="onFilter($event, 'area_sqm')"
        v-model="selectedArea"
        :min="defailtAreaSliderValue[0]"
        :max="defailtAreaSliderValue[1]"
      />
    </div>
  </div>
</template>

<script setup>
import {
  ref,
  defineEmits,
  defineProps,
  watch,
  onMounted,
  reactive,
  computed,
} from "vue";
import Multiselect from "@vueform/multiselect";
import AreaSlider from "@/components/AreaSlider.vue";
import "@vueform/multiselect/themes/default.css";
import { useI18n } from "vue-i18n";
import { useToast } from "primevue/usetoast";
import { useAppartmentStore } from "@/stores/Store";
import { useLanguageStore } from "@/stores/languageStore";

const toast = useToast();
const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();

const { t } = useI18n();

const shorty = ref(["Low Price", "High Price"]);

const floorOptions = ref([
  ...Array(8)
    .fill("")
    .map((_, index) => {
      return `${index + 1}`;
    }),
]);
const bedroomsOptions = ref([
  ...Array(6)
    .fill("")
    .map((_, index) => {
      return `${index + 1}`;
    }),
]);
const bathroomsOptions = ref([
  ...Array(9)
    .fill("")
    .map((_, index) => {
      return `${index + 1}`;
    }),
]);

const selectedFloor = ref("");
const selectedBedrooms = ref("");
const selectedBathrooms = ref("");
const selectedPtype = ref("");
const selectedAreaName = ref("");
const selectedLocation = ref("");
const selected = ref("");
const defailtAreaSliderValue = ref([100, 1000]);

const emit = defineEmits(["sort", "filter"]);

const selectedArea = ref([100, 1000]);

const onClose = (event, type) => {
  if (type == "area_name") {
    const filterdAreaName = state.bestLocationNames.find(
      (area) => area.value == event
    );
    emit("sort", {
      type: type,
      data: filterdAreaName ? filterdAreaName.name : "",
    });
  } else {
    emit("sort", { type: type, data: event ? event : "" });
  }
};

const onFilter = (type, data) => {
  emit("filter", {
    type: data ? data : [selectedArea.value[0], selectedArea.value[1]],
    data: type,
  });
  selectedArea.value = [100, 1000];
};

const props = defineProps({
  clear: {
    type: Boolean,
  },
  filters: {
    type: Object,
  },
});

const state = reactive({
  ptypes: [],
  isArabic: computed(() => languageStore.isArabic),
  languageChanged: computed(() => languageStore.languageChanged),
  bestLocation: [],
  bestLocationNames: [{ name: "", value: "" }],
  location: [],
  filters: props.filters,
  loader: false,
});

watch(
  () => props.clear,
  (newValue) => {
    if (newValue) {
      selected.value = "";
      selectedFloor.value = "";
      selectedBedrooms.value = "";
      selectedBathrooms.value = "";
      selectedPtype.value = "";
      selectedAreaName.value = "";
      selectedLocation.value = "";
      defailtAreaSliderValue.value = [100, 1000];
    }
  }
);

watch(
  () => state.languageChanged,
  async (newValue) => {
    if (newValue) {
      await getAreas();
      // await appartmentStore.delay(1);

      await getUnitTypes();
      // await appartmentStore.delay(1);

      await getProjects();
    }
  }
);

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
      setFilters();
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

const setFilters = async () => {
  if (state.filters["area"]) {
    const filterdAreaName = state.bestLocationNames.find(
      (area) => area.name == state.filters.area
    );
    selectedAreaName.value = filterdAreaName ? filterdAreaName.value : "";
  }
  state.filters["unit_feature"]
    ? (selectedPtype.value = state.filters.unit_feature)
    : "";
  state.filters["project_name"]
    ? (selectedLocation.value = state.filters.project_name)
    : "";
  state.filters["project_name__ar_"]
    ? (selectedLocation.value = state.filters.project_name__ar_)
    : "";
  state.filters["project_name"]
    ? (selectedLocation.value = state.filters.project_name)
    : "";
  state.filters["area_sqm_from"]
    ? (selectedArea.value = [
        state.filters.area_sqm_from,
        state.filters.area_sqm_to,
      ])
    : [100, 1000];
};

onMounted(async () => {
  await getUnitTypes();
  // await appartmentStore.delay(0.5);
  await getAreas();
  // await appartmentStore.delay(0.5);
  await getProjects();
});
</script>

<style scoped>
/* Lighter gold theme for active/focused multiselect border */
:deep(.multiselect.is-active) {
  border-color: #333; /* Dark border */
  box-shadow: 0 0 0 0.25rem rgba(51, 51, 51, 0.25); /* Dark focus ring */
}

/* Style for the currently selected option */
:deep(.multiselect-option.is-selected .multiselect-option__label) {
  /* Target inner label */
  background-color: transparent; /* Ensure inner label background doesn't interfere */
  color: white !important;
}
:deep(.multiselect-option.is-selected.is-pointed .multiselect-option__label) {
  /* Target inner label */
  background-color: transparent; /* Ensure inner label background doesn't interfere */
  color: white !important;
}

/* Change placeholder text color to dark */
:deep(.multiselect-placeholder) {
  color: #666 !important; /* Dark gray color */
  opacity: 1; /* Ensure placeholder is fully visible */
}

/* Set max height for the dropdown menu container */
:deep(.multiselect-dropdown) {
  max-height: 250px; /* Adjust as needed */
  padding-top: 0.2rem;
  padding-bottom: 0.2rem;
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
}

/* Change font size for the selected item */
:deep(.multiselect-single-label) {
  font-size: 0.9rem; /* Adjust the size as needed */
}
</style>
