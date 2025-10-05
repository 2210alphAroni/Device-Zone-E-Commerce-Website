 const searchToggle = document.getElementById('search-toggle');
    const searchOverlay = document.getElementById('search-overlay');

    searchToggle.addEventListener('click', () => {
      searchOverlay.classList.toggle('active');
      if (searchOverlay.classList.contains('active')) {
        searchOverlay.querySelector('input').focus();
      }
    });

    // Optional: click outside to close overlay
    searchOverlay.addEventListener('click', e => {
      if (e.target === searchOverlay) {
        searchOverlay.classList.remove('active');
      }
    });


// Get the scroll button
document.addEventListener("DOMContentLoaded", function() {
    const scrollBtn = document.getElementById("scrollTopBtn");

    // Show button only when user scrolls down from top
    window.addEventListener("scroll", () => {
        if (window.scrollY > 0) { // Scroll down from top
            scrollBtn.classList.add("show");
        } else {
            scrollBtn.classList.remove("show");
        }
    });

    // Scroll smoothly to top on click
    scrollBtn.addEventListener("click", () => {
        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });
    });
});


// Show popup on page load
document.addEventListener("DOMContentLoaded", function() {
    const popup = document.getElementById('popup');
    const closeBtn = document.getElementById('closePopup');

    // Close popup on click
    closeBtn.addEventListener('click', () => {
        popup.style.display = 'none';
    });

    // Close if clicking outside popup content
    popup.addEventListener('click', (e) => {
        if(e.target === popup){
            popup.style.display = 'none';
        }
    });
});

