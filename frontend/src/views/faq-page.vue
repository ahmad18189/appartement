<template>
  <div >
    <NavbarDark />

    <section
      class="cover-one faq-sec text-center"
      :style="{
        background: `#eff6ff url(${bg}) no-repeat`,
        backgroundSize: 'cover',
      }"
    >
      <div class="container">
        <div class="row">
          <div
            class="col-lg-12 col-md-12 position-relative z-1 faq-title-container"
          >
            <h1
              class="text-light text-center my-4"
              style="color: white !important"
            >
              {{ t("faq_page_title") }}
            </h1>
          </div>
        </div>
      </div>
    </section>

    <section class="bg-light">
      <div class="container">
        <div v-if="state.loader" class="row mb-4">
          <div
            v-for="(item, index) in Array(3)"
            class="col-lg-4 col-md-4 col-sm-12"
            :key="index"
          >
            <Skeleton width="full" height="15rem"></Skeleton>
          </div>
        </div>

        <div v-if="!state.loader && state.settings" class="row mb-4">
          <div class="col-lg-4 col-md-4 col-sm-12">
            <div class="contact-box">
              <i class="fa-solid fa-basket-shopping text-primary"></i>
              <h4 class="mb-2">{{ t("faq_contact_sales") }}</h4>
              <div
                class="d-flex justify-content-center flex-column align-items-center"
                v-if="!state.settings?.sales_email && state.loader"
              >
                <Skeleton
                  v-for="item in Array(2)"
                  :key="item"
                  width="8rem"
                  class="mb-2"
                  height="1rem"
                ></Skeleton>
              </div>
              <div v-if="state.settings?.sales_email">
                <p>{{ state.settings.sales_email }}</p>
                <span dir="ltr">{{
                  formattedPhone(state.settings.sales_phone)
                }}</span>
              </div>
            </div>
          </div>

          <div class="col-lg-4 col-md-4 col-sm-12">
            <div class="contact-box">
              <i class="fa-solid fa-user-tie text-primary"></i>
              <h4 class="mb-1">{{ t("faq_contact_support") }}</h4>
              <div
                class="d-flex justify-content-center flex-column align-items-center"
                v-if="!state.settings?.support_email && state.loader"
              >
                <Skeleton
                  v-for="item in Array(2)"
                  :key="item"
                  width="8rem"
                  class="mb-2"
                  height="1rem"
                ></Skeleton>
              </div>
              <div v-if="state.settings?.support_email">
                <p>{{ state.settings.support_email }}</p>
                <span dir="ltr">{{
                  formattedPhone(state.settings.support_phone)
                }}</span>
              </div>
            </div>
          </div>

          <div class="col-lg-4 col-md-4 col-sm-12">
            <div class="contact-box">
              <i class="fa-solid fa-phone text-primary"></i>
              <h4 class="mb-1">{{ t("faq_phone_call") }}</h4>
              <div
                class="d-flex justify-content-center flex-column align-items-center"
                v-if="!state.settings?.hot_line && state.loader"
              >
                <Skeleton width="8rem" class="mb-2" height="1rem"></Skeleton>
              </div>
              <div v-if="state.settings?.hot_line">
                <span dir="ltr">{{
                  formattedPhone(state.settings.hot_line)
                }}</span>
              </div>

              <div class="live-chat">{{ t("faq_live_call") }}</div>
            </div>
          </div>
        </div>

        <div class="row">
          <div class="col-lg-10 col-md-12 col-sm-12">
            <div class="block-header border-0 m-0 mb-3">
              <ul class="nav nav-pills mb-3" id="pills-tab" role="tablist">
                <li class="nav-item" role="presentation">
                  <router-link
                    class="nav-link active"
                    id="general-tab"
                    data-bs-toggle="pill"
                    to="#general"
                    role="tab"
                    aria-controls="general"
                    aria-selected="true"
                    >{{ t("faq_tab_general") }}</router-link
                  >
                </li>

                <li class="nav-item" role="presentation">
                  <router-link
                    class="nav-link"
                    id="payment-tab"
                    data-bs-toggle="pill"
                    to="#payment"
                    role="tab"
                    aria-controls="payment"
                    aria-selected="false"
                    >{{ t("faq_tab_payment") }}</router-link
                  >
                </li>

                <li class="nav-item" role="presentation">
                  <router-link
                    class="nav-link"
                    id="upgrade-tab"
                    data-bs-toggle="pill"
                    to="#upgrade"
                    role="tab"
                    aria-controls="upgrade"
                    aria-selected="false"
                    >{{ t("faq_tab_upgrade") }}</router-link
                  >
                </li>
              </ul>
            </div>

            <div v-if="state.loader" class="tab-content">
              <Skeleton
                v-for="(item, index) in state.Skeleton"
                :key="index"
                class="mb-4"
                width="80%"
                height="3rem"
              ></Skeleton>
            </div>

            <div v-if="!state.loader" class="tab-content" id="pills-tabContent">
              <div
                class="tab-pane fade show active"
                id="general"
                role="tabpanel"
                aria-labelledby="general-tab"
              >
                <FaqOne :data="state.questions.general" />
              </div>

              <div
                class="tab-pane fade"
                id="payment"
                role="tabpanel"
                aria-labelledby="payment-tab"
              >
                <FaqOne :data="state.questions.payment" />
              </div>

              <div
                class="tab-pane fade"
                id="upgrade"
                role="tabpanel"
                aria-labelledby="upgrade-tab"
              >
                <FaqOne :data="state.questions.upgrade" />
              </div>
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
import FaqOne from "@/components/faq-one.vue";
import FooterDark from "@/components/footer/footer-dark.vue";
import FooterTop from "@/components/footer/footer-top.vue";
import NavbarDark from "@/components/navbar/navbar-dark.vue";
import ScrollToTop from "@/components/scroll-to-top.vue";
import { useI18n } from "vue-i18n";
import { useHead } from "@vueuse/head";
import { usePageSeo } from "@/composables/usePageSeo";

import { reactive, onMounted, computed, watch } from "vue";
import { useAppartmentStore } from "@/stores/Store";
import { useToast } from "primevue/usetoast";
import { useLanguageStore } from "@/stores/languageStore";
import bg from "@/assets/img/FAQ.jpg";

const toast = useToast();
const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();

const { t } = useI18n();
usePageSeo("faq", t("faq_title"));
const state = reactive({
  settings: {},
  questions: { general: [], payment: [], upgrade: [] },
  loader: false,
  Skeleton: [...Array(4)],
  bg: localStorage.getItem("cachedBg") || "",
  isArabic: computed(() => languageStore.isArabic),
});

watch(
  () => [state.settings, state.isArabic],
  () => {
    updateHead();
  }
);

// Function to update head
const updateHead = () => {
  if (!state.settings || Object.keys(state.settings).length === 0) return;

  useHead({
    title: state.isArabic
      ? `${state.settings.website_name__ar_} - ${t("faq_page_title")}`
      : `${state.settings.website_name__en_} - ${t("faq_page_title")}`,
    meta: [
      {
        name: "description",
        content: state.isArabic
          ? state.settings.faq_description__ar_ ||
            state.settings.home_description__ar_
          : state.settings.faq_description__en_ ||
            state.settings.home_description__en_,
      },
      {
        name: "keywords",
        content: state.isArabic
          ? state.settings.faq_keywords__ar_ || state.settings.home_keyword__ar_
          : state.settings.faq_keywords__en_ ||
            state.settings.home_keyword__en_,
      },
    ],
  });
};

const formattedPhone = (phoneNumber) => {
  const phone = phoneNumber;
  // Remove any existing plus sign and add it as a separate character
  const cleanPhone = phone.replace("+", "");
  return "+" + cleanPhone;
};

const getSettings = async () => {
  state.loader = true;
  appartmentStore.getSettings().subscribe(
    async (response) => {
      state.settings = response.data.message.data.settings;
      const home_image = response?.data?.message?.data?.settings?.home_image || "";
      state.bg = appartmentStore
        .imageFormat(home_image)
        .replaceAll(" ", "%20");
      const old_image = localStorage.getItem("cachedBg");
      if (old_image !== state.bg) {
        localStorage.setItem("cachedBg", state.bg);
      }
      state.loader = false;

      // Update head after settings are loaded
      // updateHead();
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

const getQuestions = async () => {
  state.loader = true;
  appartmentStore.getQuestions().subscribe(
    (response) => {
      response.data.message.data.questions.forEach((question) => {
        if (question.type.includes("General")) {
          state.questions.general.push(question);
        } else if (question.type.includes("Payment")) {
          state.questions.payment.push(question);
        } else {
          state.questions.upgrade.push(question);
        }
      });
      state.loader = false;
    },
    () => {
      toast.add({
        severity: "error",
        summary: "settings error",
        detail: "Failed to get questions!",
        life: 3000,
      });
      state.loader = false;
    }
  );
};

onMounted(async () => {
  // await appartmentStore.delay(0.5);
  if (
    appartmentStore.settings &&
    Object.keys(appartmentStore.settings).length > 0
  ) {
    state.settings = appartmentStore.settings;
    const home_image = appartmentStore?.settings?.home_image || "";
    state.bg = appartmentStore
      .imageFormat(home_image)
      .replaceAll(" ", "%20");
    const old_image = localStorage.getItem("cachedBg");
    if (old_image !== state.bg) {
      localStorage.setItem("cachedBg", state.bg);
    }
  } else {
    await getSettings();
  }
  await getQuestions();
});
</script>

<style scoped>
/* Gold theme for FAQ nav pills */
.nav-pills .nav-link {
  background-color: #f8f9fa; /* Light background for inactive tabs */
  color: #495057 !important; /* Default text color for inactive tabs - added !important */
  border: 1px solid #dee2e6;
  margin-right: 5px; /* Add some spacing */
  transition: background-color 0.3s ease, color 0.3s ease;
}

.nav-pills .nav-link.active,
.nav-pills .show > .nav-link {
  background-color: #b99f6e; /* Gold background for active tab */
  color: white !important; /* Ensure white text */
  border-color: #b99f6e;
}

.nav-pills .nav-link:not(.active):hover {
  background-color: #a38a5e; /* Darker gold background on hover for inactive tabs */
  color: white !important; /* Ensure white text on hover */
  border-color: #a38a5e;
}

/* Style for contact info text in boxes */
.contact-box p,
.contact-box span {
  font-size: 0.95rem; /* Smaller font size */
  font-weight: 400; /* Standard weight */
  color: #333; /* Dark grey for readability */
  line-height: 1.6; /* Improved line spacing */
  display: block; /* Ensure proper spacing */
  margin-bottom: 0.25rem; /* Add a little space below each line */
}

/* Prevent applying block styles to the 'Live Call' span */
.contact-box .live-chat {
  display: inline-block; /* Or its original display value */
  line-height: normal; /* Reset line-height */
  /* Add back any specific styles .live-chat had if needed */
}

/* Reduce size of the main heading */
.faq-sec h1 {
  font-size: 2.5rem; /* Adjust this value if needed */
}

/* RTL override for FAQ page title alignment */
[dir="rtl"] .faq-title-container {
  text-align: right;
}

.row.mb-4 {
  display: flex;
  flex-wrap: wrap;
}

.contact-box {
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  min-height: 180px; /* Set minimum height for consistency */
  padding: 20px;
  text-align: center;
}
</style>
