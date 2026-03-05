<template>
  <Multiselect
    v-model="selected"
    :options="shorty"
    @input="onClose"
    placeholder="Show All"
    class="form-control px-0"
  />
</template>

<script setup>
import { ref, defineEmits, defineProps, watch } from "vue";
import Multiselect from "@vueform/multiselect";
import "@vueform/multiselect/themes/default.css";

const shorty = ref(["Low Price", "High Price"]);
const selected = ref("");
const emit = defineEmits(["sort"]);

const onClose = (event) => {
  emit("sort", event ? event : "");
};

const props = defineProps({
  clear: {
    type: Boolean,
  },
});

watch(
  () => props.clear,
  (newValue) => {
    if (newValue) {
      selected.value = "";
    }
  }
);
</script>
