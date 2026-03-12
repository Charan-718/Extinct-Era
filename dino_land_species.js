// Determine the current page and import the relevant species list
let speciesList = [];

async function loadSpeciesData() {
    const path = window.location.pathname;
    
    try {
        if (path.includes("dino_land_species.html")) {
            const { landSpeciesList } = await import("./land_species_data.js");
            speciesList = landSpeciesList;
        } else if (path.includes("dino_bird_species.html")) {
            const { birdSpeciesList } = await import("./bird_species_data.js");
            speciesList = birdSpeciesList;
        } else if (path.includes("dino_aqua_species.html")) {
            const { aquaticSpeciesList } = await import("./aqua_species_data.js");
            speciesList = aquaticSpeciesList;
        }

        initSpeciesList();
    } catch (error) {
        console.error("Error loading species data:", error);
    }
}

// DOM elements
let searchInput = document.getElementById('search-input');
let resultsContainer = document.getElementById('results-container');
let everySpeciesContainer = document.getElementById('everySpecies');

// Event listener for search
if (searchInput) {
    searchInput.addEventListener('input', handleSearch);
}

// Function to handle search
function handleSearch() {
    let query = searchInput.value.toLowerCase().trim();
    resultsContainer.innerHTML = '';

    let speciesElements = everySpeciesContainer.querySelectorAll('.each-species');

    if (query.length === 0) {
        speciesElements.forEach(element => element.style.display = 'flex');
        resultsContainer.style.display = 'none';
        return;
    }

    speciesElements.forEach(element => element.style.display = 'none');

    let filteredSpecies = speciesList.filter(species =>
        species.name.toLowerCase().includes(query)
    );

    if (filteredSpecies.length === 0) {
        resultsContainer.style.display = 'block';
        resultsContainer.innerHTML = '<div class="no-results">No species found</div>';
    } else {
        resultsContainer.style.display = 'block';
        filteredSpecies.forEach(species => displaySpecies(species, resultsContainer));
    }
}

// Function to display species
function displaySpecies(species, container) {
    let eachSpecies = document.createElement("div");
    eachSpecies.className = "each-species";

    let speciesInfoDiv = document.createElement("div");
    speciesInfoDiv.classList.add("species-info-div");
    eachSpecies.appendChild(speciesInfoDiv);

    let speciesInfoDiv2 = document.createElement("div");
    speciesInfoDiv2.classList.add("species-info-div-2", "d-flex", "flex-column", "p-3");
    speciesInfoDiv.appendChild(speciesInfoDiv2);

    let rightInfo = document.createElement("div");
    // rightInfo.style.textAlign = "right";
    // rightInfo.style.marginRight = "50px";
    speciesInfoDiv2.appendChild(rightInfo);

    let speciesName = document.createElement("h5");
    let nameHeading = document.createElement("span");
    nameHeading.textContent = "Name: ";
    speciesName.appendChild(nameHeading);
    speciesName.appendChild(document.createTextNode(species.name));
    speciesName.style.fontFamily = "Creepster";

    let speciesTimeLine = document.createElement("h6");
    let TimeLineHeading = document.createElement("span");
    TimeLineHeading.textContent = "TimeLine: ";
    speciesTimeLine.appendChild(TimeLineHeading);
    speciesTimeLine.appendChild(document.createTextNode(species.time));
    speciesTimeLine.style.fontFamily = "Creepster";
    speciesTimeLine.style.marginRight = "15px";

    rightInfo.append(speciesName, speciesTimeLine);

    let ExtinctCause = document.createElement("p");
    ExtinctCause.style.color="#2c3531"; //Color for Extiction Cause
    let CauseHeading = document.createElement("span");
    CauseHeading.textContent = "Extinction Cause: ";
    ExtinctCause.appendChild(CauseHeading);
    ExtinctCause.appendChild(document.createTextNode(species.cause));
    speciesInfoDiv2.appendChild(ExtinctCause);

    let SpeciesHabitat = document.createElement("p");
    SpeciesHabitat.style.color="#2c3531"; // Color for Habitat 
    let HabitatHeading = document.createElement("span");
    HabitatHeading.textContent = "Habitat: ";
    SpeciesHabitat.appendChild(HabitatHeading);
    SpeciesHabitat.appendChild(document.createTextNode(species.habitat));
    speciesInfoDiv2.appendChild(SpeciesHabitat);

    let speciesImg = document.createElement("img");
    speciesImg.className = "species-img-div";
    speciesImg.src = species.image;
    eachSpecies.appendChild(speciesImg);

    container.appendChild(eachSpecies);
}

// Function to initialize the species list
function initSpeciesList() {
    let speciesListBlock = document.getElementById("everySpecies");
    if (!speciesListBlock) return;

    if (resultsContainer) {
        resultsContainer.style.display = 'none';
    }

    speciesListBlock.className = "row g-4";

    speciesList.forEach(species => displaySpecies(species, speciesListBlock));
}

// Wait for DOM to load, then initialize the correct species list
window.addEventListener('DOMContentLoaded', loadSpeciesData);