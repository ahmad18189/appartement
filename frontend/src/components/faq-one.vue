<template>
  <div class="card">
    <Accordion value="0">
      <AccordionPanel
        v-for="(item, index) in props.data"
        :value="index"
        :key="index"
      >
        <AccordionHeader>{{
          !state.isArabic ? item?.title : item?.title__ar_
        }}</AccordionHeader>
        <AccordionContent>
          <p class="m-0 my-2">
            {{ !state.isArabic ? item?.answer : item?.answer__ar_ }}
          </p>
        </AccordionContent>
      </AccordionPanel>
    </Accordion>
  </div>
</template>

<script setup>
import { defineProps, computed, reactive } from "vue";
import { useLanguageStore } from "@/stores/languageStore";

const languageStore = useLanguageStore();

const props = defineProps({
  data: Array,
});

const state = reactive({
  isArabic: computed(() => languageStore.isArabic),
  languageChanged: computed(() => languageStore.languageChanged),
});
</script>

<style scoped>
/* Gold theme for Accordion Headers */
:deep(.p-accordion-header-link) {
  background-color: #f8f9fa; /* Light background for inactive headers */
  color: #495057 !important; /* Dark text for inactive headers */
  border: 1px solid #dee2e6;
  border-radius: 0; /* Remove default radius if needed */
  transition: background-color 0.3s ease, color 0.3s ease;
  margin-bottom: -1px; /* Adjust border collapse */
}

:deep(.p-accordion-header:not(.p-disabled) .p-accordion-header-link:hover) {
  background-color: #a38a5e; /* Darker gold background on hover */
  color: white !important;
  border-color: #a38a5e;
}

:deep(.p-accordion-header.p-highlight .p-accordion-header-link) {
  background-color: #b99f6e; /* Gold background for active header */
  color: white !important;
  border-color: #b99f6e;
}

:deep(
    .p-accordion-header.p-highlight:not(.p-disabled)
      .p-accordion-header-link:hover
  ) {
  background-color: #b99f6e; /* Keep gold background on hover when active */
  border-color: #b99f6e;
  color: white !important;
}

/* Adjust first/last item borders if needed */
:deep(.p-accordion .p-accordion-tab:first-child .p-accordion-header-link) {
  border-top-left-radius: 4px;
  border-top-right-radius: 4px;
}
:deep(.p-accordion .p-accordion-tab:last-child .p-accordion-header-link) {
  border-bottom-left-radius: 4px;
  border-bottom-right-radius: 4px;
}
:deep(
    .p-accordion
      .p-accordion-tab:last-child.p-highlight
      .p-accordion-header-link
  ) {
  border-bottom-left-radius: 0;
  border-bottom-right-radius: 0;
}
:deep(.p-accordion-content) {
  border: 1px solid #dee2e6;
  border-top: 0;
  border-bottom-left-radius: 4px;
  border-bottom-right-radius: 4px;
}
</style>
