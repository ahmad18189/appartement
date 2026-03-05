<template>
  <div class="project-list-wrapper">
    <div class="container">
      <!-- Projects Grid -->
      <div class="row g-2">
        <div
          v-for="(project, index) in state.projects"
          :key="index"
          class="col-lg-4 col-md-6 col-sm-12 mb-4"
        >
          <div
            class="project-card shadow-sm rounded overflow-hidden h-100 me-3"
          >
            <div class="project-thumb">
              <RouterLink :to="`/project/${project.name}`">
                <img
                  :src="
                    formatImageUrl(
                      project.media && project.media.length > 0
                        ? project.media[0].media
                        : ''
                    )
                  "
                  class="img-fluid w-100"
                  style="height: 230px; object-fit: cover"
                  :alt="
                    !state.isArabic
                      ? project.project_name
                      : project.project_name__ar_
                  "
                />
              </RouterLink>
              <div class="project-overlay">
                <span class="badge bg-primary me-2">
                  {{
                    !state.isArabic
                      ? project.type
                        ? project.type.split("/")[0].trim()
                        : ""
                      : project.type
                      ? project.type.split("/")[1].trim()
                      : ""
                  }}
                </span>
                <span class="badge bg-success mx-2">
                  {{
                    !state.isArabic
                      ? project.status
                        ? project.status.split("/")[0].trim()
                        : ""
                      : project.status
                      ? project.status.split("/")[1].trim()
                      : ""
                  }}
                </span>
              </div>
            </div>
            <div class="project-info p-3">
              <h4 class="project-title mb-2">
                <router-link
                  :to="`/project/${project.name}`"
                  class="text-decoration-none"
                >
                  {{
                    !state.isArabic
                      ? project.project_name
                      : project.project_name__ar_
                  }}
                </router-link>
              </h4>
              <div class="project-location mb-3">
                <i class="fas fa-map-marker-alt text-primary me-2"></i>
                {{
                  !state.isArabic
                    ? project.location__en_
                    : project.location__ar_
                }}
              </div>
              <div
                class="project-meta d-flex justify-content-between align-items-center"
              >
                <div class="project-area">
                  <i class="fas fa-map text-primary me-2"></i>
                  {{ state.isArabic ? project.area_ar : project.area_name }}
                </div>
                <router-link
                  :to="`/project/${project.name}`"
                  class="btn btn-sm btn-outline-primary"
                >
                  {{ t("view_details") }}
                </router-link>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Skeleton Loader -->
      <div v-if="state.loader" class="row">
        <div
          v-for="index in 6"
          :key="index"
          class="col-lg-4 col-md-6 col-sm-12 mb-4"
        >
          <div class="project-card shadow-sm rounded overflow-hidden h-100">
            <Skeleton width="full" height="230px"></Skeleton>
            <div class="p-3">
              <Skeleton width="80%" height="1.5rem" class="mb-3"></Skeleton>
              <Skeleton width="100%" height="1rem" class="mb-3"></Skeleton>
              <div class="d-flex justify-content-between">
                <Skeleton width="40%" height="1rem"></Skeleton>
                <Skeleton width="25%" height="1rem"></Skeleton>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- No Projects Found -->
      <div v-if="state.projects.length === 0 && !state.loader" class="row mt-5">
        <div class="col-12 text-center">
          <div class="no-results p-5">
            <h3>{{ t("no_projects_found") }}</h3>
            <p class="text-muted">{{ t("no_projects_message") }}</p>
          </div>
        </div>
      </div>

      <!-- Pagination - Updated to match blog-page style -->
      <div v-if="state.totalPages > 1 && !state.loader" class="row mt-4">
        <div class="col-lg-12 col-md-12 col-sm-12">
          <ul class="pagination justify-content-center">
            <!-- Previous Button -->
            <li
              class="page-item"
              :class="{ disabled: state.currentPage === 1 }"
            >
              <a
                class="page-link"
                href="#"
                @click.prevent="changePage(state.currentPage - 1)"
              >
                <i class="fas fa-arrow-left-long"></i>
              </a>
            </li>

            <!-- Dynamic Page Numbers -->
            <li
              v-for="page in paginationRange"
              :key="page"
              class="page-item"
              :class="{ active: state.currentPage === page }"
            >
              <a
                v-if="page !== '...'"
                class="page-link"
                href="#"
                @click.prevent="changePage(page)"
              >
                {{ page }}
              </a>
              <span v-else class="page-link">...</span>
            </li>

            <!-- Next Button -->
            <li
              class="page-item"
              :class="{ disabled: state.currentPage === state.totalPages }"
            >
              <a
                class="page-link"
                href="#"
                @click.prevent="changePage(state.currentPage + 1)"
              >
                <i class="fas fa-arrow-right-long"></i>
              </a>
            </li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, computed, onMounted, watch } from "vue";
import { useI18n } from "vue-i18n";
import { useToast } from "primevue/usetoast";
import { useAppartmentStore } from "@/stores/Store";
import { useLanguageStore } from "@/stores/languageStore";
import Skeleton from "primevue/skeleton";

const { t } = useI18n();
const toast = useToast();
const appartmentStore = useAppartmentStore();
const languageStore = useLanguageStore();

const state = reactive({
  projects: [],
  loader: false,
  currentPage: 1,
  pageSize: 9,
  totalProjects: 0,
  totalPages: 0,
  isArabic: computed(() => languageStore.isArabic),
  languageChanged: computed(() => languageStore.languageChanged),
});

// Computed property for pagination display
const paginationRange = computed(() => {
  const total = state.totalPages;
  const current = state.currentPage;

  if (total <= 5) {
    return Array.from({ length: total }, (_, i) => i + 1);
  }

  if (current <= 3) {
    return [1, 2, 3, "...", total];
  }

  if (current >= total - 2) {
    return [1, "...", total - 2, total - 1, total];
  }

  return [1, "...", current - 1, current, current + 1, "...", total];
});

const formatImageUrl = (url) => {
  return appartmentStore.imageFormat(url);
};

// Change page and load new projects
const changePage = (page) => {
  if (page < 1 || page > state.totalPages) return;
  window.scrollTo(0, 0); // Scroll to top like in blog-page
  state.currentPage = page;
  getProjects();
};

// Get projects from API with pagination - Fixed async/subscription pattern
const getProjects = () => {
  state.projects = [];
  state.loader = true;
  appartmentStore.getProjectList(state.currentPage, state.pageSize).subscribe(
    (response) => {
      state.projects = response.data.message.data.projects;
      state.totalProjects = response.data.message.data.total_count;
      state.totalPages = Math.ceil(state.totalProjects / state.pageSize);
      state.loader = false;
    },
    () => {
      toast.add({
        severity: "error",
        summary: "Projects error",
        detail: "Failed to get projects!",
        life: 3000,
      });
      state.loader = false;
    }
  );
};

// Watch for language changes to refresh data
watch(
  () => state.languageChanged,
  () => {
    getProjects();
  }
);

onMounted(() => {
  getProjects();
});
</script>

<style scoped>
.project-list-wrapper {
  padding: 3rem 0;
}

.project-card {
  background: #fff;
  transition: all 0.3s ease;
  height: 100%;
  display: flex;
  flex-direction: column;
}

.project-card:hover {
  box-shadow: 0 0.5rem 1rem rgba(0, 0, 0, 0.05) !important;
}

.project-thumb {
  position: relative;
  overflow: hidden;
}

.project-overlay {
  position: absolute;
  bottom: 10px;
  left: 10px;
  z-index: 1;
}

.project-info {
  flex-grow: 1;
  display: flex;
  flex-direction: column;
}

.project-title {
  font-size: 1.15rem;
  font-weight: 600;
}

.project-title a {
  color: #333;
  transition: color 0.3s ease;
}

.project-title a:hover {
  color: #bfa05d;
  text-decoration: none;
}

.project-location,
.project-area {
  font-size: 0.9rem;
  color: #6c757d;
}

.project-meta {
  margin-top: auto;
}

.badge {
  font-size: 0.75rem;
  font-weight: 500;
  padding: 0.35rem 0.75rem;
  color: #fff !important;
}

/* Updated pagination styles to match blog-page */
.pagination .page-item.active .page-link {
  background-color: #bfa05d;
  border-color: #bfa05d;
  color: white;
}

.pagination .page-link {
  color: #bfa05d;
  transition: all 0.3s ease;
  border-radius: 4px;
}

.pagination .page-link:hover {
  background-color: #bfa05d;
  border-color: #bfa05d;
  color: white;
}

.pagination .page-item.disabled .page-link {
  color: #6c757d;
  pointer-events: none;
  background-color: #fff;
  border-color: #dee2e6;
}

.pagination {
  gap: 5px;
}

.no-results {
  background-color: transparent;
  margin-bottom: 2rem;
}

/* Skeleton loading styles */
.skeleton-image {
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
}

.skeleton-title {
  height: 1.5rem;
  width: 80%;
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
  border-radius: 4px;
}

.skeleton-text {
  height: 1rem;
  width: 100%;
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
  border-radius: 4px;
}

@keyframes loading {
  0% {
    background-position: 200% 0;
  }
  100% {
    background-position: -200% 0;
  }
}
</style>
