<template>
  <div id="main-wrapper">
    <NavbarDark />
    <section
      class="cover-one faq-sec"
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
            <h2 class="ipt-title mb-3 text-center" style="color: white !important">
              {{ t("contact_title") }}
            </h2>
            <span class="ipn-subtitle text-center" style="color: white !important">{{
              t("contact_subtitle")
            }}</span>
          </div>
        </div>
      </div>
    </section>

    <section>
      <div class="container">
        <div class="row g-4">
          <div class="col-lg-7 col-md-7">
            <div class="row">
              <div class="col-lg-6 col-md-6">
                <div class="form-group">
                  <label class="mb-2 mt-2">{{ t("form_name") }}</label>
                  <input
                    v-model="name"
                    type="text"
                    class="form-control simple"
                  />
                </div>
              </div>
              <div class="col-lg-6 col-md-6">
                <div class="form-group">
                  <label class="mb-2 mt-2">{{ t("form_email") }}</label>
                  <input
                    v-model="email"
                    type="email"
                    class="form-control simple"
                  />
                </div>
              </div>
            </div>
            <div class="row">
              <div class="col-lg-6 col-md-6 mb-3">
                <label class="mb-2 mt-2">{{ t("form_subject") }}</label>
                <input
                  v-model="subject"
                  type="text"
                  class="form-control simple"
                />
              </div>
              <div class="col-lg-6 col-md-6">
                <label class="mb-2 mt-2">{{ t("form_phone") }}</label>
                <input
                  v-model="phone"
                  type="text"
                  class="form-control simple"
                />
              </div>
            </div>

            <div class="form-group">
              <label class="mb-2">{{ t("form_message") }}</label>
              <textarea
                v-model="message"
                class="form-control simple"
              ></textarea>
            </div>
            <div class="form-group mt-4">
              <Button
                class="btn fw-medium rounded full-width custom-button"
                type="button"
                :label="t('send_message')"
                icon="pi pi-search"
                size="large"
                :loading="loading"
                @click="load"
                textColor="white"
              ></Button>
            </div>
          </div>

          <div class="col-lg-5 col-md-5">
            <div class="contact-info">
              <h2 class="mt-3">{{ t("get_in_touch") }}</h2>
              <!-- <p>
                Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do
                eiusmod tempor incididunt ut labore et dolore magna aliqua.
              </p> -->

              <div class="cn-info-detail mt-4 d-flex gap-3">
                <div class="cn-info-icon">
                  <i class="fa-solid fa-house text-center"></i>
                </div>
                <div class="cn-info-content">
                  <h4 class="cn-info-title">{{ t("reach_us") }}</h4>
                  <span v-if="page_loader"
                    ><Skeleton width="10rem" class="mb-2"></Skeleton>
                  </span>
                  <span class="info-text" v-if="!page_loader">{{ 
                    state.isArabic ?contactInfo?.address__ar_ : contactInfo?.address__en_
                  }}</span>
                </div>
              </div>

              <div class="cn-info-detail mt-4 d-flex">
                <div class="cn-info-icon">
                  <i class="fa-solid fa-envelope-circle-check text-center"></i>
                </div>
                <div class="cn-info-content">
                  <h4 class="cn-info-title">{{ t("drop_mail") }}</h4>
                  <p>
                    <span v-if="page_loader"
                      ><Skeleton width="10rem" class="mb-2"></Skeleton>
                      <Skeleton width="10rem"></Skeleton>
                    </span>
                    <span class="d-flex flex-column" v-if="!page_loader">
                      <span
                        :key="index"
                        v-for="(email, index) in contactInfo?.company_emails"
                        ><a class="info-text" :href="'mailto:' + email?.email">{{
                          email?.email
                        }}</a>
                        <br
                      /></span>
                    </span>
                  </p>
                  <!-- support@Rikada.com<br />Rikada@gmail.com -->
                </div>
              </div>

              <div class="cn-info-detail -mt-5 d-flex">
                <div class="cn-info-icon">
                  <i class="fa-solid fa-phone-volume text-center"></i>
                </div>
                <div class="cn-info-content">
                  <h4 class="cn-info-title">{{ t("call_us") }}</h4>
                  <p v-if="page_loader">
                    <Skeleton width="10rem" class="mb-2"></Skeleton>
                    <Skeleton width="10rem"></Skeleton>
                  </p>
                  <p class="d-flex flex-column gap-2" v-if="!page_loader">
                    <span
                      :dir="state.isArabic ? 'rtl' : 'ltr'"
                      :key="index"
                      v-for="(phone, index) in contactInfo?.company_phones"
                      ><a
                      class="info-text"
                      dir="ltr"
                        :href="'tel:' + formattedPhone(phone?.phone_number)"
                        >{{ formattedPhone(phone?.phone_number) }}</a
                      ><br
                    /></span>
                  </p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <FooterDark />
    <ScrollToTop />
  </div>
</template>

<script setup>
import FooterDark from "@/components/footer/footer-dark.vue";
import NavbarDark from "@/components/navbar/navbar-dark.vue";
import ScrollToTop from "@/components/scroll-to-top.vue";
import { useToast } from "primevue/usetoast";
import { ref, onMounted, reactive, computed, watch } from "vue";
import { useAppartmentStore } from "@/stores/Store";
import { useI18n } from "vue-i18n";
import { useLanguageStore } from "@/stores/languageStore";
import { useHead } from "@vueuse/head";
import { usePageSeo } from "@/composables/usePageSeo";
import bg from "@/assets/img/contactus.png";

const { t, local } = useI18n();
usePageSeo("contact", t("nav_contact"));
const toast = useToast();
const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();
const loading = ref(false);
const page_loader = ref(false);

const state = reactive({
  bg: localStorage.getItem("cachedBg") || "",
  isArabic: computed(() => languageStore.isArabic),
  settings: {},
});

// Function to update head
const updateHead = () => {
  if (!state.settings || Object.keys(state.settings).length === 0) return;

  useHead({
    title: state.isArabic
      ? `${state.settings.website_name__ar_} - ${t("contact_title")}`
      : `${state.settings.website_name__en_} - ${t("contact_title")}`,
    meta: [
      {
        name: "description",
        content: state.isArabic
          ? state.settings.contact_us_description__ar_ ||
            state.settings.home_description__ar_
          : state.settings.contact_us_description__en_ ||
            state.settings.home_description__en_,
      },
      {
        name: "keywords",
        content: state.isArabic
          ? state.settings.contact_us_keywords__ar_ ||
            state.settings.home_keyword__ar_
          : state.settings.contact_us_keywords__en_ ||
            state.settings.home_keyword__en_,
      },
    ],
  });
};

watch(
  () => state.settings,
  () => {
    updateHead();
  }
);

watch(
  () => state.isArabic,
  () => {
    updateHead();
  }
);

const contactInfo = ref({});

const name = ref("");
const email = ref("");
const subject = ref("");
const message = ref("");
const phone = ref("");

const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/; // Regular expression for email validation
const phoneRegex = /^\+?[0-9]\d{1,14}$/; // Regular expression for phone number validation

const formattedPhone = (phoneNumber) => {
  const phone = phoneNumber;
  // For Arabic, we need to handle the RTL display of the phone number
  if (!state.isArabic) {
    // Remove any existing plus sign and add it as a separate character
    const cleanPhone = phone.replace("+", "");
    return "+" + cleanPhone;
  }
  return phone;
};

const load = () => {
  if (
    !name.value ||
    !email.value ||
    !subject.value ||
    !message.value ||
    !phone.value
  ) {
    toast.add({
      severity: "error",
      summary: t("invalid_contact_form_title"),
      detail: t("invalid_contact_form_detail"),
      life: 3000,
    });
    return;
  }

  if (!emailRegex.test(email.value)) {
    // Validate email format
    toast.add({
      severity: "error",
      summary: t("invalid_email_title"),
      detail: t("invalid_email_detail"),
      life: 3000,
    });
    return;
  }

  if (!phoneRegex.test(phone.value)) {
    // Validate phone format
    toast.add({
      severity: "error",
      summary: t("invalid_phone_title"), // New toast for invalid phone
      detail: t("invalid_phone_detail"), // New detail for invalid phone
      life: 3000,
    });
    return;
  }

  loading.value = true;
  setTimeout(async () => {
    await sendContact();
    loading.value = false;
  }, 200);
};

const formReset = () => {
  name.value = "";
  phone.value = "";
  subject.value = "";
  message.value = "";
  email.value = "";
};

const getContactInfo = async () => {
  page_loader.value = true;
  appartmentStore.getContactInfo().subscribe(
    async (response) => {
      contactInfo.value = response.data.message.data.contact_info;
      page_loader.value = false;
    },
    () => {
      toast.add({
        severity: "error",
        summary: "Contact info error",
        detail: "Failed to get contact info!",
        life: 3000,
      });
      page_loader.value = false;
    }
  );
};

const sendContact = async () => {
  const contactData = {
    full_name: name.value,
    email: email.value,
    subject: subject.value,
    message: message.value,
    phone: phone.value,
  };
  appartmentStore.createContact(contactData).subscribe(
    async () => {
      toast.add({
        severity: "success",
        summary: `${t("contact_success")}`,
        detail: `${t("contact_success_detail")}`,
        life: 5000,
      });
      formReset();
    },
    () => {
      toast.add({
        severity: "error",
        summary: `${t("contact_error")}`,
        detail: `${t("contact_error_detail")}`,
        life: 5000,
      });
    }
  );
};

const getSettings = async () => {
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

      // Update head after settings are loaded
      // updateHead();
    },
    () => {
      toast.add({
        severity: "error",
        summary: "Settings error",
        detail: "Failed to get settings!",
        life: 3000,
      });
    }
  );
};

onMounted(async () => {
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
  await getContactInfo();
});
</script>

<style scoped>
.page-title {
  background-color: #bfa05d;
  color: white;
  padding: 2rem 0;
  margin-bottom: 0;
}

.ipt-title {
  font-size: 2.5rem;
  font-weight: 600;
  margin: 0;
  color: white;
}

.ipn-subtitle {
  font-family: "Noto Sans Arabic", serif;
  color: white;
  font-weight: 400;
  font-size: 1.1rem;
  opacity: 1;
  display: block;
  margin-top: 0.5rem;
  font-style: italic;
  line-height: 1.6;
}

section {
  padding: 5rem 0;
}

.cn-info-icon {
  width: 60px !important;
  height: 60px !important;
  display: flex !important;
  align-items: center !important;
  /* justify-content: center !important; */
  font-size: 24px;
  color: #1a3768;
  transition: all 0.3s ease;
  line-height: normal !important;
  text-align: initial !important;
}

.cn-info-detail:hover .cn-info-icon {
}

.cn-info-detail {
  display: flex;
  align-items: flex-start;
  margin-bottom: 2rem;
}

.cn-info-content {
  padding-left: 1.5rem;
}

.cn-info-title {
  margin-bottom: 0.5rem;
  font-size: 1.25rem;
  color: #bfa05d;
}

.contact-info h2 {
  color: #bfa05d;
  font-size: 2rem;
  font-weight: 600;
  margin-bottom: 1.5rem;
}

.btn-light-primary {
  background-color: #bfa05d !important;
  color: white !important;
  border-color: #bfa05d !important;
  transition: all 0.3s ease;
}

.btn-light-primary:hover {
  background-color: #9a815a !important;
  border-color: #9a815a !important;
}

/* Gold theme for contact info icons */
.cn-info-icon .fa-solid {
  color: #bfa05d; /* Apply gold color */
    margin: 0 !important;
  padding: 0 !important;
  line-height: 1 !important;
  vertical-align: baseline !important;
  display: inline-block !important;

}

/* Styles for clearer contact detail text */
.cn-info-content > span,
.cn-info-content p {
  font-size: 0.98rem; /* Made font size smaller */
  font-weight: 400; /* Standard weight */
  color: #333; /* Dark grey for better contrast/readability */
  line-height: 1.6; /* Improved line spacing */
  display: block; /* Ensure spans behave like blocks for spacing */
}

/* Adjust line height specifically for the email/phone spans if needed */
.cn-info-content p span {
  display: inline; /* Override block display for inline items */
  line-height: normal; /* Use default line height for inline spans */
}

/* RTL override for page title alignment */
[dir="rtl"] .page-title-content {
  text-align: right;
}

/* Make all form labels bigger and apply darker gold theme */
label {
  font-size: 1.05rem; /* Adjusted font size */
  font-weight: 500;
  color: #9a815a; /* Apply darker gold theme color */
  font-family: "Noto Sans Arabic"; /* Inherit font family from parent */
}

/* Force dark text on all contact page elements */
p,
span,
h1,
h2,
h3,
h4,
h5,
h6,
.cn-info-title,
.cn-info-content,
.ipn-subtitle,
label {
  color: var(--dark-color) !important;
}

/* PrimeVue Button styles */
:deep(.p-button) {
  color: white !important;
}

:deep(.p-button .p-button-label) {
  color: white !important;
}

:deep(.p-button .p-button-text) {
  color: white !important;
}

:deep(.p-button .p-button-icon) {
  color: white !important;
}

/* Form elements */
input,
textarea,
select {
  color: var(--dark-color) !important;
}

/* Golden color for section titles - overrides the dark color */
.cn-info-title {
  color: #bfa05d !important;
}

/* Golden color for the main contact info heading */
.contact-info h2 {
  color: #bfa05d !important;
}

/* Custom button styles */
.custom-button {
  color: white !important;
}

.custom-button .p-button-label {
  color: white !important;
}

.cover-one {
  padding: 7rem 0;
  background-position: center !important;
}

.cover-one.faq-sec {
  height: 255px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.info-text {
  font-size: 0.9rem !important;
  font-weight: 400 !important;
  color: #4e5c79 !important;
}

</style>
