import { fossilsList } from "./dini_fossil_data.js";


document.addEventListener('DOMContentLoaded', function () {
    
    const searchInput = document.getElementById('search-input');
    const resultsContainer = document.getElementById('results-container');
    const fossilsContainer = document.getElementById('fossils-container');
    const backToTopBtn = document.querySelector('.back-to-top');
  
    initFossilsList();
  
    searchInput.addEventListener('input', handleSearch);
  
    window.addEventListener('scroll', () => {
      backToTopBtn.classList.toggle('visible', window.pageYOffset > 300);
    });
  
    backToTopBtn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  
    function initFossilsList() {
      fossilsContainer.innerHTML = '';
      fossilsList.forEach(fossil => displayFossil(fossil, fossilsContainer));
    }
  
    function handleSearch() {
      const query = searchInput.value.toLowerCase().trim();
      resultsContainer.innerHTML = '';
  
      if (query.length === 0) {
        fossilsContainer.style.display = 'flex';
        resultsContainer.style.display = 'none';
        return;
      }
  
      fossilsContainer.style.display = 'none';
      resultsContainer.style.display = 'block';
      resultsContainer.className = 'row';
  
      const filteredFossils = fossilsList.filter(fossil =>
        fossil.name.toLowerCase().includes(query) ||
        fossil.location.toLowerCase().includes(query) ||
        fossil.era.toLowerCase().includes(query) ||
        fossil.scientificName.toLowerCase().includes(query)
      );
  
      if (filteredFossils.length === 0) {
        resultsContainer.innerHTML = `
          <div class="col-12">
            <div class="no-results">
              <h3>No fossils found</h3>
              <p>Try searching for a different species, location, or era.</p>
            </div>
          </div>
        `;
      } else {
        filteredFossils.forEach(fossil => displayFossil(fossil, resultsContainer));
      }
    }
  
    function displayFossil(fossil, container) {
      const fossilCard = document.createElement('div');
      fossilCard.className = 'col-lg-4 col-md-6 col-sm-12';
      fossilCard.innerHTML = `
        <div class="fossil-card">
          <div class="fossil-image position-relative">
            <img src="${fossil.image}" alt="${fossil.name} fossil">
            <span class="discovery-badge">${fossil.discoveryYear}</span>
          </div>
          <div class="fossil-info">
            <h3 class="fossil-name">${fossil.name}</h3>
            <div class="fossil-meta">${fossil.scientificName} | ${fossil.era}</div>
            <p class="fossil-description">${fossil.description}</p>
            <div class="fossil-details">
              <div class="detail-item"><span class="detail-label">Age:</span> ${fossil.age}</div>
              <div class="detail-item"><span class="detail-label">Discovery:</span> ${fossil.discoveryYear} by ${fossil.discoverer}</div>
              <div class="detail-item"><span class="detail-label">Location:</span> ${fossil.location}</div>
              <div class="detail-item"><span class="detail-label">Completeness:</span> ${fossil.completeness}</div>
              <div class="detail-item"><span class="detail-label">Significance:</span> ${fossil.significance}</div>
            </div>
          </div>
        </div>
      `;
      container.appendChild(fossilCard);
    }
  });
  