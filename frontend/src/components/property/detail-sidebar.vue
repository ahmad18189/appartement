<template>
  <div>
    <div v-if="loader">
      <Skeleton width="full" height="27rem"></Skeleton>
    </div>
    <div class="details-sidebar">
      <div v-if="!loader" class="sides-widget">
        <div class="sides-widget-header bg-primary">
          <div class="agent-photo">
            <i class="fa-solid fa-headset fs-2"></i>
          </div>
          <div class="sides-widget-details mx-2">
            <h4>
              <router-link to="#" class="px-2">{{
                t("contact_title")
              }}</router-link>
            </h4>
            <a
              :href="
                'tel:' + formattedPhone(appartmentStore?.settings?.sales_phone)
              "
              class="text-white text-decoration-none"
            >
              <span
                :dir="state.isArabic ? 'ltr' : 'rtl'"
                style="color: white !important"
              >
                <i class="lni-phone-handset" style="color: white !important"></i
                >{{ formattedPhone(appartmentStore?.settings?.sales_phone) }}
              </span>
            </a>
          </div>
          <div class="clearfix"></div>
        </div>

        <div class="sides-widget-body simple-form">
          <div class="form-group">
            <label class="py-2 fs-6">{{ t("form_name") }}</label>
            <input v-model="name" type="text" class="form-control" />
          </div>
          <div class="form-group">
            <label class="py-2 fs-6">{{ t("form_email") }}</label>
            <input v-model="email" type="text" class="form-control" />
          </div>
          <div class="form-group">
            <label class="py-2 fs-6">{{ t("form_phone") }}</label>
            <input v-model="phone" type="text" class="form-control" />
          </div>
          <div class="form-group">
            <label class="py-2 fs-6">{{ t("form_message") }}</label>
            <textarea
              v-model="message"
              class="form-control"
              :rows="4"
              style="resize: none; height: 13rem"
            ></textarea>
          </div>
          <Button
            class="btn btn-light-primary fw-medium rounded full-width"
            type="button"
            :label="t('send_message')"
            icon="pi pi-search"
            size="large"
            :loading="loading"
            @click="sendMessage"
            style="color: white !important"
          ></Button>
        </div>
      </div>

      <div class="sidebar-widgets">
        <div v-if="loader">
          <Skeleton
            v-for="(item, index) in skeletonArray"
            :key="index"
            class="mt-4"
            width="full"
            height="6rem"
          ></Skeleton>
        </div>

        <div v-if="propertyData && !loader" class="sidebar_featured_property">
          <h4 class="mb-2">{{ t("featured_property_title") }}</h4>
          <div
            v-for="(item, index) in propertyData"
            :key="index"
            class="sides_list_property"
          >
            <div class="sides_list_property_thumb mx-3">
              <img
                v-if="item.photos[0].media"
                :src="appartmentStore.imageFormat(item.photos[0].media)"
                class="img-fluid"
                alt="property image"
              />
            </div>
            <div class="sides_list_property_detail">
              <h4 class="my-1">
                <router-link
                  @click="onNavigate(item.name)"
                  :to="`/property/${item.name}`"
                  >{{
                    !state.isArabic ? item.title__en_ : item.title__ar_
                  }}</router-link
                >
              </h4>
              <div
                v-if="item.project_name || item.project_name__ar_"
                class="featured-project-name mb-1"
              >
                <i class="fa-solid fa-building me-1"></i>
                {{ t("unit_project") }}:
                {{
                  !state.isArabic ? item.project_name : item.project_name__ar_
                }}
              </div>
              <span class="py-2"
                ><i class="fa-solid fa-location-dot mx-2"></i
                >{{
                  !state.isArabic ? item.address__en_ : item.location__ar_
                }}</span
              >
              <div class="lists_property_price">
                <div class="lists_property_types">
                  <div
                    v-if="item.type.includes('Sell')"
                    class="property_types_vlix sale"
                  >
                    {{ t("property_for_sell") }}
                  </div>
                  <div
                    v-if="item.type.includes('Rent')"
                    class="property_types_vlix"
                  >
                    {{ t("property_for_rent") }}
                  </div>
                </div>
                <div class="lists_property_price_value">
                  <h4>{{ formatPropertyPrice(item, appartmentStore, state.isArabic, t) }}</h4>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, defineEmits, computed, reactive } from "vue";
import { useAppartmentStore } from "@/stores/Store";
import { useLanguageStore } from "@/stores/languageStore";
import { useToast } from "primevue/usetoast";
import { useRoute } from "vue-router";
import { useI18n } from "vue-i18n";
import { formatPropertyPrice } from "@/utils/property";

const emit = defineEmits(["navigate"]);

const toast = useToast();

const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();

const { t } = useI18n();
const skeletonArray = ref([...Array(4)]);
const propertyData = ref();
const route = useRoute();

const loader = ref(false);
const loading = ref(false);

const name = ref("");
const email = ref("");
const message = ref("");
const phone = ref("");

const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/; // Regular expression for email validation
const phoneRegex = /^\+?[0-9]\d{1,14}$/; // Regular expression for phone number validation

const state = reactive({
  isArabic: computed(() => languageStore.isArabic),
  languageChanged: computed(() => languageStore.languageChanged),
});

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

const sendMessage = async () => {
  if (!name.value || !email.value || !message.value || !phone.value) return;

  if (!emailRegex.test(email.value)) {
    toast.add({
      severity: "error",
      summary: t("invalid_email_title"),
      detail: t("invalid_email_detail"),
      life: 3000,
    });

    return;
  }

  if (!phoneRegex.test(phone.value)) {
    toast.add({
      severity: "error",
      summary: t("invalid_phone_title"),
      detail: t("invalid_phone_detail"),
      life: 3000,
    });

    return;
  }

  const propertyId = route.params.id;
  await getPropertyByName(propertyId);
};

const formReset = () => {
  name.value = "";
  phone.value = "";
  message.value = "";
  email.value = "";
};

const sendContact = async (property) => {
  const contactData = {
    full_name: name.value,
    email: email.value,
    subject: `interested in property unit ${property?.name}, project ${property?.project}`,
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
    (/*err*/) => {
      toast.add({
        severity: "error",
        summary: `${t("contact_error")}`,
        detail: `${t("contact_error_detail")}`,
        life: 5000,
      });
      loading.value = false;
    }
  );
};

const getPropertyByName = async (propertyName) => {
  loading.value = true;
  appartmentStore.getPropertyByName(propertyName).subscribe(
    (response) => {
      sendContact(response.data.message.data.property)
        .then(() => {
          loading.value = false;
        })
        .catch(() => {
          loading.value = false;
        });
    },
    (/*error*/) => {
      toast.add({
        severity: "error",
        summary: "Blog info error",
        detail: "Failed to get property info!",
        life: 3000,
      });
      loading.value = false;
    }
  );
};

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
  await getProperties(1, 4);
});

const onNavigate = (name) => {
  emit("navigate", name);
};
</script>

<style scoped>
/* Override btn-light-primary specifically for this component */
.btn-light-primary {
  background-color: #b99f6e !important;
  border-color: #b99f6e !important;
  color: white !important;
}

.btn-light-primary:hover {
  background-color: #a38a5e !important;
  border-color: #a38a5e !important;
  color: white !important;
}

/* Target PrimeVue Button internal classes */
:deep(.p-button-label) {
  color: white !important;
}

:deep(.p-button) {
  color: white !important;
}

:deep(.p-button-icon) {
  color: white !important;
}

.sides-widget-header i {
  color: white !important;
}

.sides-widget-body {
  font-family: "Noto Sans Arabic", sans-serif !important;
}

.sides-widget-body .form-group label {
  color: #9a815a;
  font-size: 1.05rem;
  font-weight: 500;
  font-family: "Noto Sans Arabic", sans-serif !important;
}

.form-control {
  font-family: "Noto Sans Arabic", sans-serif !important;
}

.sides-widget-header h4 {
  font-family: "Noto Sans Arabic", sans-serif !important;
}

/* Keep other existing scoped styles */

/* Apply gold theme to Featured Property section */
.sidebar_featured_property > h4.mb-2 {
  /* Main heading */
  color: #a97c41;
}

.sides_list_property_detail > h4 > a {
  /* Property titles */
  color: #a97c41;
}

/* Removed styles for property addresses */
/*
.sides_list_property_detail > span { 
  color: #a97c41;
}
*/

.lists_property_price_value > h4 {
  /* Property prices */
  color: #a97c41;
}

/* Removed styles for location icon */
/*
.sides_list_property_detail > span > i.fa-location-dot {
  color: #a97c41;
  margin-right: 4px; 
}
*/

/* Hover effect for property titles */
.sides_list_property_detail > h4 > a:hover {
  color: darken(#a97c41, 10%); /* Darken slightly on hover */
}

/* Apply gold theme to form labels */
.sides-widget-body .form-group label {
  color: #9a815a; /* Match contact page label color */
  font-size: 1.05rem; /* Adjusted font size */
  font-weight: 500; /* Match contact page label font weight */
  font-family: "Noto Sans Arabic", sans-serif; /* Website font family */
}

/* Make all icons in the header white */
.sides-widget-header i {
  color: white !important;
}

/* Apply font family to all form elements for consistency */
.sides-widget-body .form-group input,
.sides-widget-body .form-group textarea {
  font-family: "Noto Sans Arabic", sans-serif;
}

.sides-widget-header h4 {
  font-family: "Noto Sans Arabic", sans-serif;
}

.sides-widget-body {
  font-family: "Noto Sans Arabic", sans-serif;
}

.sides-widget-body .form-group label {
  color: #9a815a;
  font-size: 1.05rem;
  font-weight: 500;
}

.sides-widget-header i {
  color: white !important;
}

.sides-widget-header h4 {
  font-family: "Noto Sans Arabic", sans-serif;
}

.form-control {
  font-family: "Noto Sans Arabic", sans-serif !important;
}

.sides-widget-header i {
  color: white !important;
}

.sides-widget-body {
  font-family: "Noto Sans Arabic", sans-serif !important;
}

.sides-widget-body .form-group label {
  color: #9a815a;
  font-size: 1.05rem;
  font-weight: 500;
  font-family: "Noto Sans Arabic", sans-serif !important;
}

.form-control {
  font-family: "Noto Sans Arabic", sans-serif !important;
}

.sides-widget-header h4 {
  font-family: "Noto Sans Arabic", sans-serif !important;
}
</style>
