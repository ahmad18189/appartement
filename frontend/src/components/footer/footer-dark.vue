<template>
  <footer class="dark-footer skin-dark-footer">
    <div>
      <div class="container">
        <div class="row">
          <div class="col-lg-3 col-md-6">
            <div class="footer-widget">
              <router-link class="nav-footer-logo" to="/">
                <!-- <span
                  class="svg-icon text-light svg-icon-2hx"
                  style="color: white !important"
                > -->
                <img
                  alt="Milestone Properties logo"
                  style="position: relative; bottom: 1.5rem"
                  class="logo-image"
                  v-if="state.lightLogo"
                  :src="state.lightLogo"
                />
                <!-- <svg
                    width="65"
                    height="65"
                    viewBox="0 0 24 24"
                    fill="none"
                    xmlns="http://www.w3.org/2000/svg"
                  >
                    <path
                      d="M15.8797 15.375C15.9797 15.075 15.9797 14.775 15.9797 14.475C15.9797 13.775 15.7797 13.075 15.4797 12.475C14.7797 11.275 13.4797 10.475 11.9797 10.475C11.7797 10.475 11.5797 10.475 11.3797 10.575C7.37971 11.075 4.67971 14.575 2.57971 18.075L10.8797 3.675C11.3797 2.775 12.5797 2.775 13.0797 3.675C13.1797 3.875 13.2797 3.975 13.3797 4.175C15.2797 7.575 16.9797 11.675 15.8797 15.375Z"
                      fill="currentColor"
                    />
                    <path
                      opacity="0.3"
                      d="M20.6797 20.6749C16.7797 20.6749 12.3797 20.275 9.57972 17.575C10.2797 18.075 11.0797 18.375 11.9797 18.375C13.4797 18.375 14.7797 17.5749 15.4797 16.2749C15.6797 15.9749 15.7797 15.675 15.7797 15.375V15.2749C16.8797 11.5749 15.2797 7.47495 13.2797 4.07495L21.6797 18.6749C22.2797 19.5749 21.6797 20.6749 20.6797 20.6749ZM8.67972 18.6749C8.17972 17.8749 7.97972 16.975 7.77972 15.975C7.37972 13.575 8.67972 10.775 11.3797 10.375C7.37972 10.875 4.67972 14.375 2.57972 17.875C2.47972 18.075 2.27972 18.375 2.17972 18.575C1.67972 19.475 2.27972 20.475 3.27972 20.475H10.3797C9.67972 20.175 9.07972 19.3749 8.67972 18.6749Z"
                      fill="currentColor"
                    />
                  </svg> -->
                <!-- </span> -->
                <Skeleton
                  v-if="state.loader"
                  width="8rem"
                  height="1rem"
                ></Skeleton>
                <!-- <h5
                  v-if="!state.loader"
                  class="fs-6 fw-bold text-light ms-1 my-2"
                  style="color: white !important"
                >
                  {{
                    !state.isArabic
                      ? state.settings.website_name__en_
                      : state.settings.website_name__ar_
                  }}
                </h5> -->
              </router-link>
              <div class="footer-add">
                <Skeleton v-if="state.loader" width="12rem"></Skeleton>
                <p v-if="!state.loader" style="color: white !important">
                  {{
                    !state.isArabic
                      ? state.contactInfo.address__en_
                      : state.contactInfo.address__ar_
                  }}
                </p>
              </div>
            </div>
          </div>

          <div class="col-lg-3 col-md-6">
            <div class="footer-widget">
              <h4 class="widget-title" style="color: white !important">
                {{ t("footer_contact_title") }}
              </h4>
              <div v-if="state.loader">
                <Skeleton
                  class="my-4"
                  :key="index"
                  v-for="(item, index) in [...Array(2)]"
                  width="12rem"
                ></Skeleton>
              </div>
              <div
                v-if="
                  state.contactInfo.company_phones &&
                  state.contactInfo.company_emails &&
                  state.contactInfo.company_phones.length >= 1 &&
                  state.contactInfo.company_emails.length >= 1
                "
              >
                <div v-if="!state.loader">
                  <p style="color: white !important">
                    <span
                      :dir="state.isArabic ? 'ltr' : 'rtl'"
                      style="color: white !important"
                    >
                      {{
                        formattedPhone(
                          state.contactInfo.company_phones[0].phone_number
                        )
                      }}
                    </span>
                  </p>
                  <p style="color: white !important">
                    {{ state.contactInfo.company_emails[0].email }}
                  </p>
                </div>
              </div>
            </div>
          </div>

          <div class="col-lg-3 col-md-6 mr-4">
            <div class="footer-widget">
              <h4 style="color: white !important" class="widget-title">
                {{ t("footer_payment_title") }}
              </h4>
              <svg
                width="150"
                height="50"
                viewBox="0 0 150 50"
                xmlns="http://www.w3.org/2000/svg"
              >
                <!-- LTR Order -->
                <template v-if="locale === 'en'">
                  <!-- Visa Logo Group -->
                  <g>
                    <rect
                      x="5"
                      y="10"
                      width="50"
                      height="30"
                      rx="3"
                      fill="#0057A0"
                    />
                    <text
                      x="30"
                      y="30"
                      font-size="16"
                      font-family="Arial"
                      font-weight="bold"
                      fill="white"
                      text-anchor="middle"
                      dominant-baseline="middle"
                    >
                      VISA
                    </text>
                  </g>
                  <!-- Mastercard Logo Group -->
                  <g>
                    <circle cx="95" cy="25" r="15" fill="#FF5F00" />
                    <circle cx="110" cy="25" r="15" fill="#EB001B" />
                    <circle
                      cx="102.5"
                      cy="25"
                      r="15"
                      fill="#F79E1B"
                      opacity="0.7"
                    />
                  </g>
                </template>
                <!-- RTL Order -->
                <template v-else>
                  <!-- Mastercard Logo Group (Shifted Left) -->
                  <g>
                    <circle cx="30" cy="25" r="15" fill="#FF5F00" />
                    <circle cx="45" cy="25" r="15" fill="#EB001B" />
                    <circle
                      cx="37.5"
                      cy="25"
                      r="15"
                      fill="#F79E1B"
                      opacity="0.7"
                    />
                  </g>
                  <!-- Visa Logo Group (Shifted Right) -->
                  <g>
                    <rect
                      x="70"
                      y="10"
                      width="50"
                      height="30"
                      rx="3"
                      fill="#0057A0"
                    />
                    <text
                      x="95"
                      y="30"
                      font-size="16"
                      font-family="Arial"
                      font-weight="bold"
                      fill="white"
                      text-anchor="middle"
                      dominant-baseline="middle"
                    >
                      VISA
                    </text>
                  </g>
                </template>
              </svg>
            </div>
          </div>

          <div
            class="col-lg-3 col-md-6 footer-widget d-flex flex-column justify-content-start"
          >
            <h4 class="widget-title" style="color: white !important">
              {{ t("footer_follow_title") }}
            </h4>
            <div v-if="state.loader" class="px-3">
              <Skeleton width="12rem" height="1.2rem"></Skeleton>
            </div>

            <ul v-if="!state.loader" class="footer-bottom-social">
              <li v-if="state.settings.tiktok">
                <a
                  :href="state.settings.tiktok"
                  target="_blank"
                  style="color: white !important"
                  ><i
                    class="fa-brands fa-tiktok fs-5"
                    style="color: white !important"
                  ></i
                ></a>
              </li>
              <li v-if="state.settings.twitter">
                <a
                  :href="state.settings.twitter"
                  target="_blank"
                  style="color: white !important"
                  ><i
                    class="fa-brands fa-twitter fs-5"
                    style="color: white !important"
                  ></i
                ></a>
              </li>
              <li v-if="state.settings.instagram">
                <a
                  :href="state.settings.instagram"
                  target="_blank"
                  style="color: white !important"
                  ><i
                    class="fa-brands fa-instagram fs-5"
                    style="color: white !important"
                  ></i
                ></a>
              </li>
              <li v-if="state.settings.linkedin">
                <a
                  :href="state.settings.linkedin"
                  target="_blank"
                  style="color: white !important"
                  ><i
                    class="fa-brands fa-linkedin fs-5"
                    style="color: white !important"
                  ></i
                ></a>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </div>

    <div class="footer-bottom">
      <div class="container">
        <div class="row align-items-center">
          <div class="col-lg-6 col-md-6">
            <Skeleton v-if="state.loader" width="6rem"></Skeleton>
            <p
              v-if="!state.loader"
              class="mb-0"
              style="color: white !important"
            >
              {{
                t("footer_copyright", {
                  year: year,
                  websiteName: !state.isArabic
                    ? state.settings.website_name__en_
                    : state.settings.website_name__ar_,
                })
              }}
            </p>
          </div>
        </div>
      </div>
    </div>
  </footer>
</template>

<script setup>
import { ref, onMounted, reactive, computed } from "vue";
import { useAppartmentStore } from "@/stores/Store";
import { useToast } from "primevue/usetoast";
import { useI18n } from "vue-i18n";
import { useLanguageStore } from "@/stores/languageStore";

const { locale, t } = useI18n();
const toast = useToast();
const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();

const state = reactive({
  loader: false,
  isArabic: computed(() => languageStore.isArabic),
  isEnglish: computed(() => languageStore.isEnglish),
  settings: {},
  contactInfo: {},
  lightLogo: localStorage.getItem("cachedLogo") || "",
});

const year = ref(new Date().getFullYear());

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

const getSettings = async () => {
  state.loader = true;
  appartmentStore.getSettings().subscribe(
    async (response) => {
      state.settings = response.data.message.data.settings;
      const tempWhiteLogo = response?.data?.message?.data?.settings?.light_logo || "";
      state.lightLogo = appartmentStore
        .imageFormat(tempWhiteLogo)
        .replaceAll(" ", "%20");

      const old_light_logo = localStorage.getItem("cachedLightLogo");
      if (old_light_logo !== state.lightLogo) {
        localStorage.setItem("cachedLightLogo", state.lightLogo);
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

const getContactInfo = async () => {
  state.loader = true;
  appartmentStore.getContactInfo().subscribe(
    async (response) => {
      state.contactInfo = response.data.message.data.contact_info;
      state.loader = false;
    },
    () => {
      toast.add({
        severity: "error",
        summary: "blogs error",
        detail: "Failed to get contact info!",
        life: 3000,
      });
      state.loader = false;
    }
  );
};

onMounted(async () => {
  await getSettings();
  await getContactInfo();
});
</script>

<style scoped>
.logo-image {
  max-width: 150px;
  max-height: 150px;
}
.dark-footer {
  background: #000000;
  color: #ffffff;
  padding: 40px 0 0;
}

.dark-footer .footer-widget {
  margin-bottom: 40px;
}

.dark-footer .widget-title {
  color: #bfa05d;
  font-size: 20px;
  margin-bottom: 25px;
  font-weight: 600;
}

.dark-footer .footer-add p,
.dark-footer .footer-widget p {
  color: #bfa05d;
  margin-bottom: 10px;
}

.dark-footer .nav-footer-logo {
  display: flex;
  align-items: center;
  margin-bottom: 1px !important;
}

.dark-footer .nav-footer-logo .svg-icon {
  color: #ffffff;
}

.dark-footer .nav-footer-logo h5 {
  color: #ffffff !important;
}

.dark-footer .footer-bottom {
  background: #1a1a1a;
  padding: 20px 0;
  margin-top: 20px;
}

.dark-footer .footer-bottom p {
  color: #ffffff;
}

.dark-footer .footer-bottom-social {
  display: flex;
  gap: 15px;
  padding: 0;
  margin: 0;
  list-style: none;
}

.dark-footer .footer-bottom-social a {
  color: #ffffff;
  font-size: 20px;
  transition: all 0.3s ease;
}

.dark-footer .footer-bottom-social a:hover {
  color: #ffffff;
  transform: translateY(-3px);
}

.dark-footer .footer-bottom-social a i {
  color: #ffffff;
}

.dark-footer .text-light {
  color: #ffffff !important;
}

.dark-footer .text-primary {
  color: #ffffff !important;
}
</style>
