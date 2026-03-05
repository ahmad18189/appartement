<template>
  <div id="main-wrapper">
    <NavbarDark />

    <ProjectDetail />

    <FooterTop :bg="'theme-bg'" />
    <FooterDark />
    <ScrollToTop />
  </div>
</template>

<script setup>
import NavbarDark from "@/components/navbar/navbar-dark.vue";
import FooterTop from "@/components/footer/footer-top.vue";
import FooterDark from "@/components/footer/footer-dark.vue";
import ScrollToTop from "@/components/scroll-to-top.vue";
import ProjectDetail from "@/components/project/project-detail.vue";
</script>
