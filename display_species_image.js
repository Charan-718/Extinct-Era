import { landSpeciesList } from "./land_species_data.js";
import { birdSpeciesList } from "./bird_species_data.js";
import { aquaticSpeciesList } from "./aqua_species_data.js";


function displaySpeciesImage(predictedSpecies) {
    // Search in all lists
    const speciesData =
        landSpeciesList.find(species => species.name === predictedSpecies) ||
        birdSpeciesList.find(species => species.name === predictedSpecies) ||
        aquaticSpeciesList.find(species => species.name === predictedSpecies);

    // If species is found, get the image; otherwise, use a default image
    const speciesImage = speciesData ? speciesData.image : "default-image.jpg";

    // Display the result
    document.getElementById("speciesImageContainer").innerHTML = `
        <img src="${speciesImage}" alt="${predictedSpecies}" width="300px" />
    `;
}
// Export the function so it can be used in other scripts
export { displaySpeciesImage };



