// INITIALIZE DATE
function updateDate() {
  const options = {
    weekday: "long",
    year: "numeric",
    month: "long",
    day: "numeric",
  };
  const today = new Date().toLocaleDateString("en-US", options);
  const dateElement = document.getElementById("currentDate");
  if (dateElement) {
    dateElement.textContent = today;
  }
}

// LOGIN PAGE BACKGROUND ANIMATION
document.addEventListener("DOMContentLoaded", function () {
  // Initialize date on page load
  updateDate();

  // Background animation for login page (if on login page)
  const bgMain = document.getElementById("bgMain");
  const bgBlur = document.getElementById("bgBlur");

  if (bgMain && bgBlur) {

    const images = [
      "/static/images/pupbg.jpg",
      "/static/images/pupbg1.jpg",
      "/static/images/pupbg2.jpg",
      "/static/images/pupbg3.jpg",
      "/static/images/pupbg4.jpg",
    ];

    // Preload all images
    images.forEach((src) => {
      const img = new Image();
      img.src = src;
    });

    let current = 0;

    // Set initial image
    bgMain.style.backgroundImage = `url(${images[current]})`;
    bgMain.style.opacity = 1;

    function changeBackground() {
      const next = (current + 1) % images.length;

      // Set next image on blur layer
      bgBlur.style.backgroundImage = `url(${images[next]})`;
      bgBlur.style.opacity = 1;

      // Fade out main layer
      bgMain.style.opacity = 0;

      // After fade
      setTimeout(() => {
        // Swap images
        bgMain.style.backgroundImage = `url(${images[next]})`;
        bgMain.style.opacity = 1;

        // Hide blur layer
        bgBlur.style.opacity = 0;

        current = next;
      }, 1000);
    }

    // Change background every 20 seconds
    setInterval(changeBackground, 20000);
  }

  // COMPOSE MESSAGE FORM HANDLER (if on compose message page)
  const composeForm = document.getElementById("composeForm");
  if (composeForm) {
    composeForm.addEventListener("submit", function (e) {
      e.preventDefault();

      // Get form values
      const to = document.getElementById("msgTo").value;
      const subject = document.getElementById("msgSubject").value;
      const body = document.getElementById("msgBody").value;

      // Show success message
      const successDiv = document.createElement("div");
      successDiv.style.cssText =
        "background: #d4edda; color: #155724; padding: 15px; border-radius: 6px; margin-bottom: 20px;";
      successDiv.textContent = "Message sent successfully! (demo only)";
      this.insertBefore(successDiv, this.firstChild);

      // Clear form
      this.reset();

      // Remove success message after 3 seconds
      setTimeout(() => successDiv.remove(), 3000);
    });
  }
});
