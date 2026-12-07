
document.addEventListener("DOMContentLoaded", function () {

    // Add a small entrance animation to the page
    const sections = document.querySelectorAll(
        ".dashboard-content, .research-card, .action-card"
    );

    sections.forEach(function (section, index) {
        section.style.animation = `fadeIn 0.6s ease ${index * 0.1}s both`;
    });

    // Automatically hide flash messages
    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(function (alert) {
        setTimeout(function () {
            alert.style.transition = "opacity 0.5s ease";
            alert.style.opacity = "0";

            setTimeout(function () {
                alert.remove();
            }, 500);
        }, 4000);
    });

});