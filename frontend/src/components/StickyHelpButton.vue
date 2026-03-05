<template>
  <div class="help-button" @click="openHelp">
    <svg
      width="20"
      height="20"
      viewBox="0 0 24 24"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
    >
      <circle cx="12" cy="12" r="10" fill="white" />
      <!-- White background -->
      <path
        d="M12 17h.01M11 10a2 2 0 1 1 2 2c-.34 1-.68 1.33-1 2"
        stroke="black"
        stroke-width="2"
        stroke-linecap="round"
        stroke-linejoin="round"
      />
    </svg>
    <span class="help-text mt-2">{{ t("sticky_help_button_text") }}</span>
  </div>
</template>

<script setup>
import { useRouter } from "vue-router";
import { useI18n } from "vue-i18n";

const { t } = useI18n();
const router = useRouter();

const openHelp = () => {
  router.push("/contact");
};
</script>

<style scoped>
/* Sticky Help Button */
.help-button {
  position: fixed;
  right: 0;
  top: 50%;
  transform: translateY(-50%);
  /* background: linear-gradient(to bottom, #074da3, #074da3); */ /* Old background */
  /* background: #b8860b; */ /* Previous gold theme background */
  background: #c6a664; /* New gold shade from image */
  /* color: white; */ /* Old text color */
  color: white; /* Keeping white text */
  padding: 10px;
  width: 40px;
  height: 120px;
  border-radius: 2px 0 0 5px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  font-size: 14px;
  text-transform: uppercase;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
  cursor: pointer;
  transition: all 0.3s ease-in-out;
}

.help-button:hover {
  /* background: linear-gradient(to bottom, #0059c0, #003580); */ /* Old hover background */
  /* background: #a1740a; */ /* Previous darker gold hover */
  background: #af955a; /* Darker shade of new gold for hover */
}

/* Help Icon */
.help-button i {
  font-size: 22px;
  margin-bottom: 5px;
}

/* Rotated Text */
.help-text {
  writing-mode: vertical-rl;
  text-align: center;
}
</style>
