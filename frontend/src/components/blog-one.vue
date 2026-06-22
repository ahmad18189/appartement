<template>
  <div v-if="state.loader" class="row justify-content-center g-4">
    <div
      class="col-xl-4 col-lg-4 col-md-6"
      :key="index"
      v-for="(item, index) in skeletonArray"
    >
      <div class="location-property-wrap rounded-4 p-2">
        <Skeleton width="full" height="20rem"></Skeleton>
      </div>
    </div>
  </div>

  <div v-if="!state.loader" class="row justify-content-center g-4">
    <div
      v-for="(item, index) in blogData"
      :key="index"
      class="col-xl-4 col-lg-4 col-md-6"
    >
      <div class="blog-wrap-grid h-100 shadow">
        <div class="blog-thumb">
          <router-link :to="getBlogPath(item, state.isArabic)"
            ><img
              :src="appartmentStore.imageFormat(item.thumbnail)"
              class="img-fluid image-style"
              alt="blog image"
          /></router-link>
        </div>
        <div class="blog-info">
          <span class="post-date label bg-seegreen text-light"
            ><i class="ti ti-calendar" style="color: white !important"></i
            >{{ item.created_at }}</span
          >
        </div>
        <div class="blog-body">
          <h4 class="bl-title">
            <router-link :to="getBlogPath(item, state.isArabic)">{{
              !state.isArabic ? item.title__en_ : item.title__ar_
            }}</router-link>
          </h4>
          <p
            v-html="
              !state.isArabic
                ? item.content__en_?.slice(0, 150)
                : item.content__ar_?.slice(0, 150)
            "
            style="font-size: 15px; color: #4e5c79; font-weight: 400"
            class="my-2"
          ></p>
          <router-link
            :to="getBlogPath(item, state.isArabic)"
            class="text-primary fw-medium"
            >{{ t("blog_continue_reading")
            }}<i
              class="fa-solid ms-2 px-1"
              :class="{
                'fa-arrow-right': !state.isArabic,
                'fa-arrow-left': state.isArabic,
              }"
            ></i
          ></router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref, reactive, computed } from "vue";
import { useToast } from "primevue/usetoast";
import { useAppartmentStore } from "@/stores/Store";
import { useLanguageStore } from "@/stores/languageStore";
import { useI18n } from "vue-i18n";
import { getBlogPath } from "@/utils/blog";

const { t } = useI18n();
const toast = useToast();

const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();

const blogData = ref();
const skeletonArray = ref([...Array(3)]);

const state = reactive({
  loader: false,
  isArabic: computed(() => languageStore.isArabic),
  languageChanged: computed(() => languageStore.languageChanged),
});

const getBlogs = async (page, page_size) => {
  state.loader = true;
  appartmentStore.getBlogs(page, page_size).subscribe(
    async (response) => {
      blogData.value = response.data.message.data.blogs;
      state.loader = false;
    },
    () => {
      toast.add({
        severity: "error",
        summary: "blogs error",
        detail: "Failed to get blogs!",
        life: 3000,
      });
      state.loader = false;
    }
  );
};

onMounted(async () => {
  // await appartmentStore.delay(0.5);
  await getBlogs(1, 3);
});
</script>

<style scoped>
.image-style {
  height: 250px;
  max-height: 250px;
  width: 100%;
  object-fit: cover;
}

.blog-wrap-grid {
  background: #fff;
  border-radius: 8px;
  transition: all 0.3s ease;
}

.blog-thumb {
  position: relative;
  overflow: hidden;
  border-radius: 8px 8px 0 0;
}

.blog-info {
  padding: 1rem;
}

.blog-body {
  padding: 0 1.5rem 1.5rem 1.5rem;
}

.post-date {
  background-color: #c9b278 !important;
  padding: 0.4rem 1rem;
  border-radius: 4px;
  font-size: 0.9rem;
  color: white !important;
}

.post-date * {
  color: white !important;
}

.post-date i {
  margin-right: 0.5rem;
}

.bl-title {
  margin: 0.5rem 0;
  font-size: 1.25rem;
}

.bl-title a {
  color: #333;
  text-decoration: none;
  transition: color 0.3s ease;
}

.bl-title a:hover {
  color: #bfa05d;
}

.text-primary {
  color: #bfa05d !important;
  text-decoration: none;
  transition: all 0.3s ease;
}

.text-primary:hover {
  color: #9a815a !important;
}

.shadow {
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1) !important;
}

p {
  color: #999;
}
</style>
