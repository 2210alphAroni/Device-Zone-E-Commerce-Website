💻 About the Website

Your project is a smartphone e-commerce web application built using Django (backend) with HTML, CSS, and JavaScript (frontend).

It dynamically loads product and homepage content from the Django database using template tags such as:

{{ home.title }}
{{ home.des }}
{% for s in slide %}

⚙️ Features (from index.html and typical setup)

🏠 Dynamic Homepage: Displays featured and new arrival phones using Django models.

🖼️ Image Slider: Auto-rotating phone banners built with JavaScript.

🎉 Popup System: Promotional popup integrated dynamically from the Django backend.

📱 Hero Section: Highlight product title, description, and “Shop Now” button linked to product pages.

🧭 Navigation & Footer: Managed via base.html for consistency across all pages.

💡 Responsive Design: CSS ensures compatibility across desktop and mobile devices.

🧰 Tools Used

Frontend: HTML5, CSS3, JavaScript (interactive slider & popup)

Backend: Django (Python)

Template Engine: Django Template Language (DTL)

Database: SQLite / PostgreSQL (depending on your Django setup)

Static Assets: Managed via Django’s static file configuration
