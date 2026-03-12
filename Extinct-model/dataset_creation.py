import pandas as pd
import random

random.seed(42)

# Strongly correlate each species with unique extinction reason and lifespan range
species_profiles = {
    "Tyrannosaurus Rex": ("Asteroid Impact", (65, 70), "Forest"),
    "Megalodon": ("Climate Change", (10, 15), "Ocean"),
    "Dodo": ("Human Impact", (0.5, 1.5), "Tropical Islands"),
    "Woolly Mammoth": ("Climate Change", (1, 5), "Polar"),
    "Smilodon": ("Predation", (2, 3), "Grassland"),
    "Titanoboa": ("Natural Disaster", (50, 60), "Rainforest"),
    "Quetzalcoatlus": ("Asteroid Impact", (65, 67), "Desert"),
    "Hallucigenia": ("Natural Disaster", (500, 505), "Ocean"),
    "Therizinosaurus": ("Disease", (70, 75), "Desert"),
    "Cave Bear": ("Climate Change", (3, 5), "Mountain")
}

# Create 100,000 samples with tight ranges per species
data = []
entries_per_species = 100000 // len(species_profiles)

for species, (reason, year_range, habitat) in species_profiles.items():
    for _ in range(entries_per_species):
        years = round(random.uniform(*year_range), 3)
        data.append([species, years, reason, habitat])

random.shuffle(data)

# Save to CSV
df = pd.DataFrame(data, columns=["Species_Name", "Years_Lived (Million Years)", "Extinction_Reason", "Habitat"])
df.to_csv("extinct_species_dataset.csv", index=False)

print("High-accuracy dataset saved as 'extinct_species_dataset.csv'")
