<template>
  <section
    class="image-cover gold-bg py-10 "
    :style="{ background: `url(${bg || backgroundImage}) no-repeat`, backgroundSize: 'cover' }"
    style="display: flex;flex-direction: column; align-items: center; justify-content: center; min-height: 500px;"
  >
    <div class="container position-relative z-1">
      <div class="row justify-content-center">
        <div class="col-lg-8 col-md-8">
          <div class="caption-wrap-content text-center">
            <h2 class="fs-1 mb-5" style="color: #ffffff !important">
              {{ t("cta1_title") }}
            </h2>

            <router-link
              to="/grid"
              class="btn btn-cta-gold fw-medium rounded"
              >{{ t("cta1_button") }}</router-link
            >
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import backgroundImage from "@/assets/img/ctaBanner.png";
import { useI18n } from "vue-i18n";
import { defineProps } from "vue";

const { t } = useI18n();
defineProps({
  bg: {
    type: String,
    default: () => "",
    required: true,
  },
});

</script>

<style scoped>
.image-cover {
  position: relative;
}

.gold-bg {
  background-color: #bfa05d;
}

.py-6 {
  padding-top: 6rem !important;
  padding-bottom: 6rem !important;
}

.caption-wrap-content h2,
.caption-wrap-content p {
  color: #ffffff;
}

.caption-wrap-content h2 {
  font-size: 2.5rem;
  font-weight: 700;
}

.caption-wrap-content p {
  font-size: 1.1rem;
  opacity: 0.9;
  max-width: 600px;
  margin-left: auto;
  margin-right: auto;
}

.btn-cta-gold {
  background-color: white;
  color: #bfa05d;
  border: 1px solid white;
  padding: 12px 30px;
  border-radius: 5px;
  font-weight: 600;
  text-transform: uppercase;
  transition: all 0.3s ease;
}

.btn-cta-gold:hover {
  background-color: #f8f9fa;
  color: #a4885a;
  border-color: #f8f9fa;
}

[dir="rtl"] .caption-wrap-content {
  text-align: center;
}
</style>
