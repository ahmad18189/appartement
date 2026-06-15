<template>
  <div>
    <div
      class="header"
      style="z-index: 100"
      :class="{
        'header-fixed': scroll,
        'header-light head-shadow': scroll,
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
            class="logo-image"
            v-if="scroll && state.darkLogo"
            alt="website logo"
            :src="state.transparentLogo"
          />

          <img
            v-if="!scroll && state.darkLogo"
            :src="state.transparentLogo"
            alt="website logo"
            class="d-none d-lg-block logo-image"
          />
          <img
            v-if="!scroll && state.darkLogo"
            :src="state.transparentLogo"
            alt="website logo"
            class="d-block d-lg-none logo-image"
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
              >✕</span
            >
            <ul
              class="nav-menu d-flex gap-2 navBar-font-size"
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
                <router-link
                  to="/"
                  class="d-flex align-items-center"
                  style="font-size: clamp(0.875rem, 1.5vw, 1rem)"
                  >{{ t("home") }}</router-link
                >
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
                  class="d-flex align-items-center"
                  style="font-size: clamp(0.875rem, 1.5vw, 1rem)"
                  >{{ t("nav_about") }}</router-link
                >
              </li>

              <li
                :class="{
                  active: ['/projects'].includes(current),
                }"
                @mouseenter="handleMouseEnter('projects-page')"
                @mouseleave="handleMouseLeave('projects-page')"
              >
                <router-link
                  to="/projects"
                  class="d-flex align-items-center"
                  style="font-size: clamp(0.875rem, 1.5vw, 1rem)"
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
                  class="d-flex align-items-center"
                  style="font-size: clamp(0.875rem, 1.5vw, 1rem)"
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
                  class="d-flex align-items-center"
                  style="font-size: clamp(0.875rem, 1.5vw, 1rem)"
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
                <router-link
                  to="/faq"
                  class="d-flex align-items-center"
                  style="font-size: clamp(0.875rem, 1.5vw, 1rem)"
                >
                  {{ t("nav_faq") }}
                </router-link>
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
                  class="d-flex align-items-center"
                  style="font-size: clamp(0.875rem, 1.5vw, 1rem)"
                  >{{ t("nav_contact") }}</router-link
                >
              </li>
            </ul>
          </div>
          <ul class="d-flex align-items-center gap-4 nav-right-actions">
            <!-- Login -->
            <li class="nav-login-li">
              <a
                href="/login"
                class="btn btn-primary btn-sm nav-login-link"
                style="font-size: clamp(0.875rem, 1.5vw, 1rem)"
              >{{ t("nav_login") }}</a>
            </li>
            <!-- Language Switcher -->
            <li>
              <span
                @click="switchLanguage"
                class="text-navbar-icon-gold fw-bold"
                style="
                  cursor: pointer;
                  font-size: clamp(0.875rem, 1.5vw, 1.125rem);
                "
                role="button"
                tabindex="0"
                aria-label="Switch language to {{ i18n.locale.value === 'en' ? 'Arabic' : 'English' }}"
              >
                {{ i18n.locale.value === "en" ? "AR" : "EN" }}
              </span>
            </li>

            <li
              v-if="windowWidth <= 1200"
              class="position-relative"
              :class="{ 'ms-4': i18n.locale.value === 'en' }"
            >
              <div>
                <div
                  class="nav-toggle"
                  @click="toggle = !toggle"
                  aria-label="Toggle navigation menu"
                ></div>
              </div>
            </li>
            <!-- End Language Switcher -->
          </ul>
        </nav>
      </div>
    </div>
    <div class="clearfix"></div>
  </div>
</template>

<script setup>
import { onMounted, ref, reactive, onBeforeUnmount, watch } from "vue";
import { useI18n } from "vue-i18n";
import { useRoute } from "vue-router";
import { useToast } from "primevue/usetoast";
import { useAppartmentStore } from "@/stores/Store";

const { t } = useI18n();
const toast = useToast();
const appartmentStore = useAppartmentStore();
const i18n = useI18n();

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
  logo: localStorage.getItem("cachedLogo") || "",
  darkLogo: localStorage.getItem("cachedDarkLogo") || "",
  whiteLogo: localStorage.getItem("cachedWhiteLogo") || "",
  transparentLogo: localStorage.getItem("cachedTransparentLogo") || "",
  Skeleton: [...Array(1)],
});

const scroll = ref(false);

const getSettings = async () => {
  state.loader = true;
  appartmentStore.getSettings().subscribe(
    async (response) => {
      const tempLogo =
        response?.data?.message.data?.settings?.website_logo || "";
      const tempDarkLogo =
        response?.data?.message?.data?.settings?.dark_logo || "";
      const tempWhiteLogo =
        response.data?.message?.data?.settings?.light_logo || "";
      const tempTransparentLogo =
        response.data?.message?.data?.settings?.transparent_logo || "";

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

// Function to switch language
const switchLanguage = () => {
  i18n.locale.value = i18n.locale.value === "en" ? "ar" : "en";
};
</script>

<style scoped>
.logo-image {
  max-width: 180px;
  max-height: 100px;
}

/* تنسيق روابط القائمة */
.nav-menu > li > a {
  /* color: #ffffff !important; */
  transition: all 0.3s ease;
}

/* عند التمرير يتحول اللون للداكن */
.header-light .nav-menu > li > a {
  color: #333333 !important;
}

/* تنسيق الروابط المفعلة */
.nav-menu > li.active > a {
  color: #bfa05d !important;
}

/* تنسيق عند تحريك المؤشر */
.nav-menu > li > a:hover {
  color: #bfa05d !important;
}

/* Gold color for navbar icon */
.text-navbar-icon-gold {
  color: #b99f6e !important;
}

/* Toggle menu animation */
.nav-menus-wrapper {
  transition: left 0.3s ease-in-out, opacity 0.3s ease-in-out !important;
  opacity: 1;
}

@media (max-width: 991px) {
  .nav-menus-wrapper {
    box-shadow: 0 0 15px rgba(0, 0, 0, 0.5);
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

/* Login button: responsive on small screens / phone so it doesn't overflow */
.nav-login-li {
  min-width: 0;
  flex-shrink: 1;
}

.nav-login-link {
  min-width: 0;
  max-width: 100%;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

@media (max-width: 768px) {
  .nav-right-actions {
    gap: 0.5rem !important;
  }

  .nav-login-link {
    padding: 0.3rem 0.5rem;
    font-size: 0.8rem !important;
    max-width: 110px;
  }
}

@media (max-width: 480px) {
  .nav-right-actions {
    gap: 0.35rem !important;
  }

  .nav-login-link {
    padding: 0.25rem 0.4rem;
    font-size: 0.75rem !important;
    max-width: 90px;
  }
}
</style>
