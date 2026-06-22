<template>
  <div>
    <div class="single-widgets widget_category">
      <h4 class="title">{{ t("blog_sidebar_categories") }}</h4>

      <ul v-if="state.loader">
        <li v-for="(item, index) in skeletonArray" :key="index">
          <Skeleton width="full" height="2rem" class="mb-1"></Skeleton>
        </li>
      </ul>

      <ul v-if="!state.loader">
        <li v-for="(item, index) in blogCategories" :key="index">
          <router-link class="text-decoration-none" to=""
            >{{ item }}
          </router-link>
        </li>
      </ul>
    </div>

    <div class="single-widgets widget_thumb_post">
      <h4 class="title mb-4">{{ t("blog_sidebar_trending") }}</h4>
      <div v-if="state.loader">
        <Skeleton
          v-for="(item, index) in skeletonArray"
          width="full"
          height="3.5rem"
          class="mb-4"
          :key="index"
        ></Skeleton>
      </div>

      <ul v-if="!state.loader && blogData">
        <li v-for="(item, index) in blogData" :key="index">
          <span class="left">
            <img
              :src="appartmentStore.imageFormat(item.thumbnail)"
              alt=""
              class=""
            />
          </span>
          <span class="right">
            <router-link
              @click="onNavigate(getBlogSlug(item, state.isArabic))"
              class="feed-title title-size"
              :to="getBlogPath(item, state.isArabic)"
              >{{
                !state.isArabic
                  ? item.title__en_?.slice(0, 40)
                  : item.title__ar_?.slice(0, 40)
              }}</router-link
            >
            <span class="post-date"
              ><i class="ti ti-calendar"></i
              >{{ item.creation.split(" ")[0] }}</span
            >
          </span>
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref, defineEmits, reactive, computed, watch } from "vue";
import { useToast } from "primevue/usetoast";
import { useAppartmentStore } from "@/stores/Store";
import { useLanguageStore } from "@/stores/languageStore";
import { useI18n } from "vue-i18n";
import { getBlogPath, getBlogSlug } from "@/utils/blog";

const { t } = useI18n();
const emit = defineEmits(["navigate"]);

const toast = useToast();
const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();

const state = reactive({
  loader: false,
  isArabic: computed(() => languageStore.isArabic),
  languageChanged: computed(() => languageStore.languageChanged),
});

const blogData = ref();
const blogCategories = ref();
const skeletonArray = ref([...Array(5)]);

watch(
  () => state.languageChanged,
  async () => {
    await getCategories();
  }
);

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

const getCategories = async () => {
  state.loader = true;
  appartmentStore.getCategories().subscribe(
    async (response) => {
      blogCategories.value = response.data.message.data.categories.map(
        (category) =>
          !state.isArabic
            ? category.split("/")[0].trim()
            : category.split("/")[1].trim()
      );
      state.loader = false;
    },
    () => {
      toast.add({
        severity: "error",
        summary: "bestLocation error",
        detail: "Failed to get best categories!",
        life: 3000,
      });
      state.loader = false;
    }
  );
};

const onNavigate = (name) => {
  emit("navigate", name);
};

onMounted(async () => {
  await getBlogs(1, 5);
  await getCategories();
});
</script>

<style scoped>
.title-size {
  font-size: 0.885rem !important;
}

/* Apply gold theme to sidebar elements */
h4.title {
  color: #a97c41;
}

.widget_category ul li a {
  color: #a97c41;
  text-decoration: none;
  transition: color 0.3s ease;
}

.widget_category ul li a:hover {
  color: darken(#a97c41, 10%);
}

.widget_thumb_post ul li .feed-title {
  color: #a97c41;
  transition: color 0.3s ease;
}

.widget_thumb_post ul li .feed-title:hover {
  color: darken(#a97c41, 10%);
}

.widget_thumb_post ul li .post-date {
  color: #a97c41;
}

/* Optional: Style calendar icon */
.widget_thumb_post ul li .post-date .ti-calendar {
  color: #a97c41;
  /* margin-right: 4px; */ /* Uncomment to adjust spacing */
}
</style>
