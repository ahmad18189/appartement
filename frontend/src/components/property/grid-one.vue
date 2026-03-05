<template>
  <div v-if="loader" class="row justify-content-center g-4">
    <div
      v-for="(item, index) in skeletonArray"
      :key="index"
      class="col-xl-4 col-lg-4 col-md-6 col-sm-12"
    >
      <Skeleton width="full" height="20rem"></Skeleton>
    </div>
  </div>

  <div v-if="!loader" class="row justify-content-center g-4">
    <div
      v-for="(item, index) in propertyData"
      :key="index"
      class="col-xl-4 col-lg-4 col-md-6 col-sm-12"
    >
      <GridLayout :item="item" :border="border" :locale="locale" />
    </div>
  </div>
</template>

<script setup>
import { defineProps, ref, onMounted } from "vue";
import GridLayout from "./grid-layout.vue";
import { useAppartmentStore } from "@/stores/Store";
import { useToast } from "primevue/usetoast";
import { useI18n } from "vue-i18n";

const { locale } = useI18n();
const toast = useToast();
const appartmentStore = useAppartmentStore();

const skeletonArray = ref([...Array(6)]);
const propertyData = ref([]);
const loader = ref(false);

const getProperties = async (page, page_size) => {
  loader.value = true;
  appartmentStore.getProperties(page, page_size).subscribe(
    async (response) => {
      propertyData.value = response.data.message.data.properties;
      loader.value = false;
    },
    () => {
      toast.add({
        severity: "error",
        summary: "properties error",
        detail: "Failed to get properties!",
        life: 3000,
      });
      loader.value = false;
    }
  );
};

onMounted(async () => {
  // await appartmentStore.delay(0.5);
  await getProperties(1, 6);
});

defineProps({
  border: Boolean,
});
</script>
