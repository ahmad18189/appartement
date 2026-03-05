<!-- eslint-disable no-mixed-spaces-and-tabs -->
<template>
  <div>
    <div
      class="header"
      :class="{
        'header-fixed': scroll,
        'header-transparent dark': transparent,
        'header-light ': !transparent,
      }"
    >
      <div class="container">
        <nav
          id="navigation"
          class="d-flex justify-content-between align-items-center"
          :class="
            windowWidth > 1200
              ? 'navigation navigation-landscape'
              : 'navigation navigation-portrait'
          "
        >
          <img
            @click="navigateToHome"
            class="logo-image"
            v-if="state.transparentLogo"
            :src="state.transparentLogo"
            alt="website logo"
            aria-label="Home"
          />
          <div
            class="nav-menus-wrapper"
            :class="{ 'nav-menus-wrapper-open': toggle || windowWidth > 1200 }"
            :style="{
              left: windowWidth <= 1200 && !toggle ? '-100%' : '0%',
              display: windowWidth <= 1200 ? 'block' : 'block',
            }"
          >
            <span
              class="nav-menus-wrapper-close-button"
              @click="toggle = !toggle"
              aria-label="Close menu"
              >✕</span
            >
            <ul
              class="nav-menu d-flex gap-2"
              :class="{ 'flex-column': toggle }"
            >
              <li
                :class="{
                  active: ['/'].includes(current),
                  show:
                    activeMenu['index-page'] &&
                    activeMenu['index-page']['main'],
                }"
                @mouseenter="handleMouseEnter('index-page')"
                @mouseleave="handleMouseLeave('index-page')"
              >
                <router-link to="/" class="d-flex align-items-center fs-6">{{
                  t("home")
                }}</router-link>
              </li>

              <li
                :class="{
                  active: ['/about-us'].includes(current),
                  show:
                    activeMenu['index-page'] &&
                    activeMenu['index-page']['main'],
                }"
                @mouseenter="handleMouseEnter('feature-page')"
                @mouseleave="handleMouseLeave('feature-page')"
              >
                <router-link
                  to="/about-us"
                  class="d-flex align-items-center fs-6"
                  >{{ t("nav_about") }}</router-link
                >
              </li>

              <li
                :class="{
                  active: ['/projects'].includes(current),
                  show:
                    activeMenu['index-page'] &&
                    activeMenu['index-page']['main'],
                }"
                @mouseenter="handleMouseEnter('projects-page')"
                @mouseleave="handleMouseLeave('projects-page')"
              >
                <router-link
                  to="/projects"
                  class="d-flex align-items-center fs-6"
                >
                  {{ t("nav_projects") }}
                </router-link>
              </li>

              <li
                :class="{
                  active: ['/grid'].includes(current),
                  show:
                    activeMenu['index-page'] &&
                    activeMenu['index-page']['main'],
                }"
                @mouseenter="handleMouseEnter('listing-page')"
                @mouseleave="handleMouseLeave('listing-page')"
              >
                <router-link
                  to="/grid"
                  class="d-flex align-items-center fs-6"
                  >{{ t("nav_properties") }}</router-link
                >
              </li>

              <li
                :class="{
                  active: ['/blog'].includes(current),
                  show:
                    activeMenu['index-page'] &&
                    activeMenu['index-page']['main'],
                }"
                @mouseenter="handleMouseEnter('feature-page')"
                @mouseleave="handleMouseLeave('feature-page')"
              >
                <router-link
                  to="/blog"
                  class="d-flex align-items-center fs-6"
                  >{{ t("nav_blogs") }}</router-link
                >
              </li>

              <li
                :class="{
                  active: ['/faq'].includes(current),
                  show:
                    activeMenu['index-page'] &&
                    activeMenu['index-page']['main'],
                }"
                @mouseenter="handleMouseEnter('feature-page')"
                @mouseleave="handleMouseLeave('feature-page')"
              >
                <router-link to="/faq" class="d-flex align-items-center fs-6">{{
                  t("nav_faq")
                }}</router-link>
              </li>

              <li
                :class="{
                  active: ['/contact'].includes(current),
                  show:
                    activeMenu['index-page'] &&
                    activeMenu['index-page']['main'],
                }"
                @mouseenter="handleMouseEnter('feature-page')"
                @mouseleave="handleMouseLeave('feature-page')"
              >
                <router-link
                  to="/contact"
                  class="d-flex align-items-center fs-6"
                  >{{ t("nav_contact") }}</router-link
                >
              </li>
            </ul>
          </div>
          <ul class="d-flex align-items-center gap-4">
            <!-- Language Switcher -->
            <li>
              <span
                @click="switchLanguage"
                class="text-primary fw-bold"
                style="
                  cursor: pointer;
                  font-size: clamp(0.875rem, 1.5vw, 1.125rem);
                "
                aria-label="Switch language"
              >
                {{ locale === "en" ? "AR" : "EN" }}
              </span>
            </li>
            <!-- Mobile Toggle Button (Moved here) -->
            <li
              v-if="windowWidth <= 1200"
              class="position-relative"
              :class="{ 'ms-4': locale === 'en' }"
            >
              <div
                class="nav-toggle"
                @click="toggle = !toggle"
                aria-label="Toggle navigation menu"
              ></div>
            </li>
          </ul>
        </nav>
      </div>
    </div>
  </div>
</template>

<script setup>
import {
  onMounted,
  ref,
  defineProps,
  reactive,
  onBeforeUnmount,
  watch,
} from "vue";
import { useI18n } from "vue-i18n";

import { useRoute, useRouter } from "vue-router";
import { useAppartmentStore } from "@/stores/Store";
import { useToast } from "primevue/usetoast";

defineProps({
  transparent: Boolean,
});

const { t, locale } = useI18n();
const toast = useToast();
const appartmentStore = useAppartmentStore();
const router = useRouter();

const activeMenu = ref({});
const route = useRoute();
const toggle = ref(false);
const current = ref(route.path);
const windowWidth = ref(window.innerWidth);
// Watch for route changes to update current path
watch(
  () => route.path,
  (newPath) => {
    current.value = newPath;
  }
);

const state = reactive({
  loader: false,
  Skeleton: [...Array(1)],
  // websiteTitle: localStorage.getItem("cachedTitle") || "",
  logo: localStorage.getItem("cachedLogo") || "",
  darkLogo: localStorage.getItem("cachedDarkLogo") || "",
  whiteLogo: localStorage.getItem("cachedWhiteLogo") || "",
  transparentLogo: localStorage.getItem("cachedTransparentLogo") || "",
});

const scroll = ref(false);

const getSettings = async () => {
  state.loader = true;
  appartmentStore.getSettings().subscribe(
    async (response) => {
      const tempLogo =
        response.data?.message?.data?.settings?.website_logo || "";
      const tempDarkLogo =
        response.data?.message?.data?.settings?.dark_logo || "";
      const tempWhiteLogo =
        response.data?.message?.data?.settings?.light_logo || "";
      const tempTransparentLogo =
        response.data.message?.data?.settings?.transparent_logo || "";

      state.logo = appartmentStore.imageFormat(tempLogo).replaceAll(" ", "%20");
      state.darkLogo = appartmentStore
        .imageFormat(tempDarkLogo)
        .replaceAll(" ", "%20");
      state.whiteLogo = appartmentStore
        .imageFormat(tempWhiteLogo)
        .replaceAll(" ", "%20");
      state.transparentLogo = appartmentStore
        .imageFormat(tempTransparentLogo)
        .replaceAll(" ", "%20");

      const old_logo = localStorage.getItem("cachedLogo");
      if (old_logo !== state.logo) {
        localStorage.setItem("cachedLogo", state.logo);
      }

      const old_dark_logo = localStorage.getItem("cachedDarkLogo");
      if (old_dark_logo !== state.darkLogo) {
        localStorage.setItem("cachedDarkLogo", state.darkLogo);
      }

      const old_white_logo = localStorage.getItem("cachedWhiteLogo");
      if (old_white_logo !== state.whiteLogo) {
        localStorage.setItem("cachedWhiteLogo", state.whiteLogo);
      }

      const old_transparent_logo = localStorage.getItem(
        "cachedTransparentLogo"
      );
      if (old_transparent_logo !== state.transparentLogo) {
        localStorage.setItem("cachedTransparentLogo", state.transparentLogo);
      }

      // state.websiteTitle =
      //   response.data.message.data.settings.website_name__en_;
      // const olg_title = localStorage.getItem("cachedTitle");
      // if (olg_title !== state.websiteTitle) {
      //   localStorage.setItem("cachedTitle", state.websiteTitle);
      // }
      state.loader = false;
    },
    () => {
      toast.add({
        severity: "error",
        summary: "settings error",
        detail: "Failed to get settings!",
        life: 3000,
      });
      state.loader = false;
    }
  );
};

const navigateToHome = () => {
  router.push("/");
};

const switchLanguage = () => {
  locale.value = locale.value === "en" ? "ar" : "en";
};

const handleResize = () => {
  windowWidth.value = window.innerWidth;
};

const handleScroll = () => {
  if (window.scrollY >= 50) {
    scroll.value = true;
  } else {
    scroll.value = false;
  }
};

onMounted(async () => {
  await getSettings();
  window.scrollTo(0, 0);
  window.addEventListener("resize", handleResize);
  window.addEventListener("scroll", handleScroll);

  // Add index variables to menu items for staggered animation
  const menuItems = document.querySelectorAll(".nav-menu > li");
  menuItems.forEach((item, index) => {
    item.style.setProperty("--li-index", index);
  });
});

onBeforeUnmount(() => {
  window.removeEventListener("resize", handleResize);
  window.removeEventListener("scroll", handleScroll);
});

const handleMouseEnter = (menu, submenu = "main") => {
  if (!activeMenu.value[menu]) {
    activeMenu.value[menu] = {};
  }
  activeMenu.value[menu][submenu] = true;
};

const handleMouseLeave = (menu, submenu = "main") => {
  if (activeMenu.value[menu]) {
    activeMenu.value[menu][submenu] = false;
  }
};
</script>

<style scoped>
.logo-image {
  max-width: 180px;
  max-height: 100px;
  cursor: pointer;
}

/* Gold theme for active nav links */
.nav-menu > li > a {
  transition: all 0.3s ease;
}

.nav-menu > li.active > a {
  color: #bfa05d !important;
}

.nav-menu > li > a:hover {
  color: #bfa05d !important;
}

/* Ensure dropdown/submenus also use gold */
.nav-menu .nav-submenu li.active > a,
.nav-menu .nav-submenu li a:hover {
  color: #bfa05d !important;
}

/* Toggle menu animation */
.nav-menus-wrapper {
  transition: left 0.3s ease-in-out, opacity 0.3s ease-in-out !important;
  opacity: 1;
}

@media (max-width: 991px) {
  .nav-menus-wrapper {
    box-shadow: 0 0 15px rgba(0, 0, 0, 0.1);
    opacity: 1;
  }

  .nav-menus-wrapper:not(.nav-menus-wrapper-open) {
    opacity: 0.2;
  }

  /* Add slight slide down animation for menu items */
  .nav-menu > li {
    transform: translateY(0);
    transition: transform 0.3s ease !important;
    transition-delay: calc(0.05s * var(--li-index, 0)) !important;
  }

  .nav-menus-wrapper:not(.nav-menus-wrapper-open) .nav-menu > li {
    transform: translateY(-10px);
  }
}

/* Ensure links are still responsive */
.nav-menu > li > a,
.nav-menu > li > a:hover {
  transition: color 0.3s ease !important;
}

/* Ensure all menu elements and their states have transitions */
.nav-menu,
.nav-menu li,
.nav-menu li:hover,
.nav-menu li.active,
.nav-menu li.show {
  transition: all 0.3s ease !important;
}

/* Remove any possible pointer-events issues */
.nav-menu li a {
  pointer-events: auto !important;
}
</style>
