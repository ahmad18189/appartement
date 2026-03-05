<template>
  <section class="call-to-act-wrap gold-bg">
    <div class="container">
      <div class="row">
        <div class="col-lg-12">
          <div class="call-to-act">
            <div class="call-to-act-head">
              <h3 style="color: white !important">{{ t("cta_title") }}</h3>
              <span style="color: white !important">{{
                t("cta_subtitle")
              }}</span>
            </div>
            <router-link to="/contact" class="btn btn-call-to-act">{{
              t("cta_button")
            }}</router-link>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { defineProps } from "vue";
import { useI18n } from "vue-i18n";

const { t } = useI18n();

defineProps({
  bg: String,
});
</script>

<style scoped>
.ff-top {
  position: relative;
  padding: 4rem 0;
  background: #c7ab6c;
}

.gold-bg {
  background: #bfa05d;
  color: #fff;
  padding: 40px 0;
}

.call-to-act {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
}

.call-to-act-head {
  flex: 1;
}

.call-to-act-head h3 {
  color: #fff;
  font-size: 28px;
  margin-bottom: 15px;
  font-weight: 600;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.1);
}

.call-to-act-head span {
  color: rgba(255, 255, 255, 0.9);
  font-size: 18px;
  display: block;
}

.btn-call-to-act {
  background: #ffffff;
  color: #333333;
  padding: 12px 35px;
  border-radius: 30px;
  font-weight: 500;
  transition: all 0.3s ease;
  white-space: nowrap;
  text-decoration: none;
  display: inline-block;
  animation: border-pulse 2s infinite;
  position: relative;
}

@keyframes border-pulse {
  0% {
    box-shadow: 0 0 0 0 rgba(255, 255, 255, 0.7);
  }
  70% {
    box-shadow: 0 0 0 10px rgba(255, 255, 255, 0);
  }
  100% {
    box-shadow: 0 0 0 0 rgba(255, 255, 255, 0);
  }
}

.btn-call-to-act.router-link-active {
  background: #333333;
  color: #ffffff;
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
  border-color: #ffffff;
}

.btn-call-to-act:focus {
  outline: none;
  box-shadow: 0 0 0 3px rgba(255, 255, 255, 0.2);
}

@media (max-width: 768px) {
  .call-to-act {
    flex-direction: column;
    text-align: center;
  }

  .gold-bg {
    padding: 30px 0;
  }

  .call-to-act-head h3 {
    font-size: 24px;
  }

  .call-to-act-head span {
    font-size: 16px;
  }
}

/* RTL adjustments */
[dir="rtl"] .call-to-act {
  /* text-align: right; Uncomment if needed, flex handles most */
}

/* Ensure text aligns right within the head section */
[dir="rtl"] .call-to-act-head {
  text-align: right;
}

/* Add specific RTL adjustments if flexbox doesn't fully cover alignment */
</style>
