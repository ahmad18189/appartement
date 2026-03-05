<template>
  <div id="main-wrapper">
    <NavbarDark />

    <section class="error-wrap">
      <div class="container">
        <div class="row justify-content-center">
          <div class="col-lg-6 col-md-10">
            <div class="text-center">
              <img :src="errorImg" class="img-fluid" alt="" />

              <router-link class="btn btn-primary px-5 mt-5" to="/">{{
                t("back_to_home")
              }}</router-link>
            </div>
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
import errorImg from "@/assets/img/404.png";
import FooterDark from "@/components/footer/footer-dark.vue";
import FooterTop from "@/components/footer/footer-top.vue";
import NavbarDark from "@/components/navbar/navbar-dark.vue";
import ScrollToTop from "@/components/scroll-to-top.vue";
import { useI18n } from "vue-i18n";

const { t } = useI18n();
</script>
