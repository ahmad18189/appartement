const path = require("path");
const { defineConfig } = require("@vue/cli-service");

module.exports = defineConfig({
  transpileDependencies: true,
  lintOnSave: false, // Disable ESLint checking
  outputDir: path.resolve(__dirname, "../appartement/public/frontend"),
  publicPath: "/assets/appartement/frontend/", // Match your build script path
  chainWebpack: (config) => {
    config.resolve.alias.set("@", path.resolve(__dirname, "src"));
    config.target("web");
    // Disable ESLint during build
    config.plugins.delete("eslint");
  },
  configureWebpack: {
    output: {
      chunkFormat: "array-push",
      clean: true,
    },
    target: ["web", "es2015"],
  },
});
