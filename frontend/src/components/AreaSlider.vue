<template>
  <div class="d-flex flex-column align-items-center w-100">
    <label class="fw-bold mb-2" v-if="withLabel">{{
      t("filter_area_label")
    }}</label>

    <Slider
      v-model="areaRange"
      @slideend="onChange"
      :min="min"
      :max="max"
      :step="10"
      :range="true"
      class="w-100 custom-slider"
    />

    <div
      class="d-flex justify-content-between w-100 mt-2 px-1 small text-muted"
    >
      <span>{{ areaRange[0] }} m²</span>
      <span>{{ areaRange[1] }} m²</span>
    </div>
  </div>
</template>

<script setup>
import { ref, defineProps, defineEmits } from "vue";
import Slider from "primevue/slider";
import { useI18n } from "vue-i18n";

const { t } = useI18n();

// Props for customization
const props = defineProps({
  min: { type: Number, default: 0 },
  max: { type: Number, default: 500 },
  withLabel: { type: Boolean, default: true },
  modelValue: {
    type: Array,
    default: () => [0, 500],
  },
});

const emit = defineEmits(["update:modelValue"]);

const areaRange = ref([...props.modelValue]);

const onChange = (event) => {
  emit("update:modelValue", event.value);
};
</script>

<style scoped>
label.fw-bold {
  color: #333; /* Black theme color */
}

.custom-slider .p-slider-range {
  background-color: #333; /* Black for the selected range */
  height: 6px;
}
.custom-slider .p-slider-handle {
  border: 2px solid #333; /* Black border */
  background-color: white;
  width: 1.25rem;
  height: 1.25rem;
  top: 50%;
  transform: translateY(-50%); /* Center handle vertically */
  border-radius: 50%;
  cursor: pointer;
}

.custom-slider {
  height: 6px;
  background-color: #e9ecef; /* Light gray for the unselected track */
}

.small.text-muted span {
  color: #333 !important; /* Black theme color like the label */
  font-weight: 500; /* Slightly bolder */
}
</style>
