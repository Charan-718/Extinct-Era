import pandas as pd
import random

# Set a random seed for consistency
random.seed(42)

# Define species, extinction causes, and habitats
species_habitat = {
    "Tyrannosaurus Rex": "Forest", "Triceratops": "Grassland", "Velociraptor": "Desert",
    "Spinosaurus": "Wetlands", "Megalodon": "Ocean", "Dodo": "Tropical Islands",
    "Woolly Mammoth": "Polar", "Smilodon": "Grassland", "Quagga": "Grassland",
    "Thylacine": "Forest", "Steller’s Sea Cow": "Ocean", "Passenger Pigeon": "Forest",
    "Irish Elk": "Mountain", "Plesiosaur": "Ocean", "Ichthyosaur": "Ocean",
    "Mosasaurus": "Ocean", "Dimetrodon": "Swamp", "Archelon": "Ocean",
    "Dunkleosteus": "Freshwater", "Titanoboa": "Rainforest", "Basilosaurus": "Ocean",
    "Giant Moa": "Forest", "Great Auk": "Coastal", "Haast’s Eagle": "Mountain",
    "Caspian Tiger": "Forest", "Baiji River Dolphin": "Freshwater", "Xenacanthus": "Freshwater",
    "Hallucigenia": "Ocean", "Tylosaurus": "Ocean", "Therizinosaurus": "Desert",
    "Megatherium": "Forest", "Cave Bear": "Mountain", "Brontosaurus": "Swamp",
    "Deinonychus": "Forest", "Pteranodon": "Coastal", "Quetzalcoatlus": "Desert",
    "Aurochs": "Grassland", "Macrauchenia": "Grassland", "Megaloceros": "Tundra",
    "Ambulocetus": "Swamp", "Arthropleura": "Swamp", "Platybelodon": "Grassland",
    "Gastornis": "Forest", "Gigantopithecus": "Jungle", "Terror Birds": "Grassland",
    "Pterodaustro": "Wetlands", "Hyaenodon": "Plains", "Sivatherium": "Savanna",
    "Pontolis": "Coastal", "Beelzebufo": "Swamp", "Ophthalmosaurus": "Ocean",
    "Daeodon": "Grassland"
}

extinction_causes = ["Asteroid Impact", "Climate Change", "Human Impact", "Natural Disaster", "Predation", "Disease"]

# Ensure equal representation of each species
data = []
for sp in species_habitat.keys():
    for _ in range(200):  # Generate the same number of entries per species
        years_lived = round(random.uniform(0.001, 500), 3)
        cause = random.choice(extinction_causes)
        habitat = species_habitat[sp]
        data.append([sp, years_lived, cause, habitat])

# Shuffle data to remove ordering patterns
random.shuffle(data)

# Create DataFrame and save CSV
df = pd.DataFrame(data, columns=["Species_Name", "Years_Lived (Million Years)", "Extinction_Reason", "Habitat"])
df.to_csv("extinct_species_dataset_with_habitat.csv", index=False)

print("Balanced dataset saved!")
