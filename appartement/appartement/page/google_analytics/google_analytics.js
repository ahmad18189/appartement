frappe.pages["google-analytics"].on_page_load = function (wrapper) {
  var page = frappe.ui.make_app_page({
    parent: wrapper,
    title: "",
    single_column: true,
  });

  // Fetch settings to get the dashboard URL
  frappe.call({
    method: "frappe.client.get_value",
    args: {
      doctype: "Settings",
      fieldname: "google_dashboard_key",
    },
    callback: function (response) {
      if (response.message && response.message.google_dashboard_key) {
        renderDashboard(wrapper, response.message.google_dashboard_key);
      } else {
        $(wrapper)
          .find(".layout-main-section")
          .html(
            `<div class="text-center text-muted">
            <p>Please configure the Google Dashboard Key in Settings</p>
          </div>`,
          );
      }
    },
  });
};

function renderDashboard(wrapper, dashboardUrl) {
  // Add iframe content to page
  $(wrapper).find(".layout-main-section").html(`
    <style>
      body {
        overflow: hidden;
      }
      .layout-main-section {
        overflow: hidden;
      }
      .responsive-iframe-container {
        position: relative;
        width: 100%;
        height: 0;
        padding-bottom: 150%;
        overflow: hidden;
        margin: 0 auto;
        max-width: 100%;
      }
      .responsive-iframe-container iframe {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        border: none;
      }
      @media (min-width: 768px) {
        .responsive-iframe-container {
          padding-bottom: 100%;
          width: 100%;
        }
      }
      @media (min-width: 992px) {
        .responsive-iframe-container {
          padding-bottom: 80%;
          width: 100%;
        }
      }
      @media (min-width: 1200px) {
        .responsive-iframe-container {
          width: 100%;
        }
      }
      .report-container {
        padding: 0;
        text-align: center;
        height: 100vh;
        overflow: hidden;
        box-sizing: border-box;
      }
      .report-title {
        margin-bottom: 20px;
        font-family: Arial, sans-serif;
        color: #333;
      }
    </style>
    <div class="report-container">
      <div class="responsive-iframe-container">
        <iframe
          src="${dashboardUrl}"
          frameborder="0"
          style="border: 0"
          allowfullscreen
          scrolling="no"
          sandbox="allow-storage-access-by-user-activation allow-scripts allow-same-origin allow-popups allow-popups-to-escape-sandbox"
        ></iframe>
      </div>
    </div>
  `);
}
