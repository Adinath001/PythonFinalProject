// static/js/main.js

// Run after DOM is ready
document.addEventListener("DOMContentLoaded", function () {
  // 1) Enable Bootstrap 5 tooltips if any
  if (window.bootstrap) {
    const tooltipTriggerList = [].slice.call(
      document.querySelectorAll('[data-bs-toggle="tooltip"]')
    );
    tooltipTriggerList.forEach(function (tooltipTriggerEl) {
      new bootstrap.Tooltip(tooltipTriggerEl);
    });
  }

  // 2) Smooth scroll to top when any element with .scroll-to-top is clicked
  const scrollToTopButtons = document.querySelectorAll(".scroll-to-top");
  scrollToTopButtons.forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      e.preventDefault();
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  });

  // 3) Warn user if they try to leave payment page before submitting
  const paymentForm = document.querySelector("form.payment-form");
  if (paymentForm) {
    let isSubmitting = false;

    paymentForm.addEventListener("submit", function () {
      isSubmitting = true;
    });

    window.addEventListener("beforeunload", function (e) {
      if (!isSubmitting) {
        e.preventDefault();
        e.returnValue = "";
      }
    });
  }

  // 4) Small helper: highlight active nav link based on current URL
  const currentPath = window.location.pathname;
  const navLinks = document.querySelectorAll(".navbar-nav .nav-link");

  navLinks.forEach(function (link) {
    const href = link.getAttribute("href");
    if (href && currentPath.startsWith(href) && href !== "/") {
      link.classList.add("active");
    }
  });
});
