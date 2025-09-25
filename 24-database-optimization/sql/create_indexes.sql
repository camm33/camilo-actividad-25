-- índices recomendados para Jardinería (Camilo Romero)
CREATE INDEX idx_sales_plant ON plant_sales(plant_id);
CREATE INDEX idx_sales_gardener ON plant_sales(gardener_id);
CREATE INDEX idx_plants_species ON plants(species);
