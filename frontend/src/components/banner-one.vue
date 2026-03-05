<template>
  <div class="featured_slick_gallery gray home-slider">
    <div class="featured_slick_gallery-slide">
      <div
        v-for="(photo, index) in props.item.photos"
        :key="index"
        class="featured_slick_padd"
      >
        <div class="mfp-gallery">
          <img
            v-if="photo"
            :src="appartmentStore.imageFormat(photo.media)"
            class="img-fluid mx-auto"
            alt="Property Image"
          />
        </div>
      </div>
    </div>
    <!-- <router-link to="" class="btn-view-pic">View photos</router-link> -->
  </div>
</template>

<script setup>
import { nextTick, onMounted, ref, defineProps, watch } from "vue";
import $ from "jquery";
import "slick-carousel";
import "slick-carousel/slick/slick.css";
import "slick-carousel/slick/slick-theme.css";
import { useAppartmentStore } from "@/stores/Store";

const appartmentStore = useAppartmentStore();

const initialized = ref(false);

const props = defineProps({
  item: Object,
  locale: String,
});

const initializeSlickSlider = () => {
  nextTick(() => {
    const slider = $(".featured_slick_gallery-slide");
    try {
      if (slider.length > 0) {
        if (slider.hasClass("slick-initialized")) {
          slider.slick("unslick");
        }
        slider.slick({
          dots: false,
          infinite: true,
          speed: 300,
          slidesToShow: 2,
          slidesToScroll: 1,
          autoplay: true,
          autoplaySpeed: 2000,
          rtl: props.locale === "ar",
          responsive: [
            {
              breakpoint: 768,
              settings: {
                arrows: true,
                centerMode: true,
                centerPadding: "20px",
                slidesToShow: 3,
              },
            },
            {
              breakpoint: 480,
              settings: {
                arrows: false,
                centerMode: true,
                centerPadding: "20px",
                slidesToShow: 1,
              },
            },
          ],
        });
      }
    } catch (error) {
      console.error("Error initializing Slick Slider:", error);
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
    if (newLocale !== oldLocale && initialized.value) {
      // Ensure the slider DOM element is ready if needed
      nextTick(() => {
        initializeSlickSlider();
      });
    }
  }
);
</script>

<!-- <style scoped>
.image-style {
  height: 500px;
  min-height: 400px;
}
</style> -->
