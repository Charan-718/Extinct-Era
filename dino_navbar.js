document.addEventListener('DOMContentLoaded', function() {
    // Create the navbar element
    const navbar = document.createElement('nav');
    navbar.className = 'navbar navbar-expand-lg shadow stickytop p-0';
    
    // Set the HTML content for the navbar
    navbar.innerHTML = `
        <a href="dino_landing_page.html" class="navbar-brand d-flex align-items-center ">
            <img class="mt-1" style="height: 120px; width: 150px;" src="Extinct-Era-Design.png">

        </a>
        <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarCollapse">
            <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse" id="navbarCollapse">
            <div class="navbar-nav m-auto p-4 p-lg-0">
                <a href="dino_landing_page.html" class="nav-item nav-link">Home</a>
                <a href="dino_fossil_dig.html" class="nav-item nav-link">Fossil Dig</a>
                <a href="dino_predict.html" class="nav-item nav-link">Species Prediction</a>
                <a href="contact.html" class="nav-item nav-link">Quiz</a>
                <a href="contact.html" class="nav-item nav-link">De-Extinction</a>
                <a href="contact.html" class="nav-item nav-link">About Us</a>
                <a href="contact.html" class="nav-item nav-link">Contact</a>
            </div>
            <a href="dino_species.html" class="btn btn-danger py-4 px-lg-5 d-none d-lg-block">Explore Now<i class="fa fa-arrow-right ms-3"></i></a>
        </div>
    `;
    
    // Find the current page URL
    const currentPage = window.location.pathname.split("/").pop();
    
    // Set active class for the current page
    const navLinks = navbar.querySelectorAll('.nav-item.nav-link');
    navLinks.forEach(link => {
        const linkHref = link.getAttribute('href');
        if (linkHref === currentPage || 
            (currentPage === '' && linkHref === 'index.html') ||
            (currentPage === '/' && linkHref === 'index.html')) {
            link.classList.add('active');
        }
    });
    
    // Insert the navbar at the beginning of the body
    document.body.insertBefore(navbar, document.body.firstChild);
});