-- Namunaviy mahsulotlar (narxlarni admin panel orqali yangilang)

-- Fairy seriyasi (inverter, uy uchun)
INSERT OR IGNORE INTO products (name, series, category, btu, area_min, area_max, price, features, warranty_years)
VALUES
('Gree Fairy 9', 'Fairy', 'Uy', 9000, 15, 25, 4200000, 'Inverter (doimiy harorat, 30-50% kam elektr) - G-AI 2.0 aqlli boshqaruv - Wi-Fi orqali telefondan boshqarish - Qishda -30 darajada ham ishlaydi', 10),
('Gree Fairy 12', 'Fairy', 'Uy', 12000, 25, 35, 5800000, 'Inverter (doimiy harorat, 30-50% kam elektr) - G-AI 2.0 aqlli boshqaruv - Wi-Fi orqali telefondan boshqarish - Qishda -30 darajada ham ishlaydi', 10),
('Gree Fairy 18', 'Fairy', 'Uy', 18000, 35, 50, 8500000, 'Inverter (doimiy harorat, 30-50% kam elektr) - G-AI 2.0 aqlli boshqaruv - Wi-Fi orqali telefondan boshqarish - Qishda -30 darajada ham ishlaydi', 10),
('Gree Fairy 24', 'Fairy', 'Uy', 24000, 50, 70, 11000000, 'Inverter (doimiy harorat, 30-50% kam elektr) - G-AI 2.0 aqlli boshqaruv - Wi-Fi orqali telefondan boshqarish - Qishda -30 darajada ham ishlaydi', 10);

-- Iceberg seriyasi (inverter, uy uchun)
INSERT OR IGNORE INTO products (name, series, category, btu, area_min, area_max, price, features, warranty_years)
VALUES
('Gree Iceberg 9', 'Iceberg', 'Uy', 9000, 15, 25, 3800000, 'Inverter (elektr tejaydigan) - Havoni tozalovchi ionlashtiruvchi filtr - Qishda -30 darajada ishlaydi', 5),
('Gree Iceberg 12', 'Iceberg', 'Uy', 12000, 25, 35, 5200000, 'Inverter (elektr tejaydigan) - Havoni tozalovchi ionlashtiruvchi filtr - Qishda -30 darajada ishlaydi', 5),
('Gree Iceberg 18', 'Iceberg', 'Uy', 18000, 35, 50, 7800000, 'Inverter (elektr tejaydigan) - Havoni tozalovchi ionlashtiruvchi filtr - Qishda -30 darajada ishlaydi', 5);

-- Pular seriyasi (on/off, ekonom)
INSERT OR IGNORE INTO products (name, series, category, btu, area_min, area_max, price, features, warranty_years)
VALUES
('Gree Pular 9', 'Pular', 'Uy', 9000, 15, 25, 2800000, 'Tejamkor narxdagi model - Oddiy On/Off boshqaruv - O''zbekiston issig''ida +53 darajagacha ishlaydi', 5),
('Gree Pular 12', 'Pular', 'Uy', 12000, 25, 35, 3900000, 'Tejamkor narxdagi model - Oddiy On/Off boshqaruv - O''zbekiston issig''ida +53 darajagacha ishlaydi', 5),
('Gree Pular 18', 'Pular', 'Uy', 18000, 35, 50, 5500000, 'Tejamkor narxdagi model - Oddiy On/Off boshqaruv - O''zbekiston issig''ida +53 darajagacha ishlaydi', 5),
('Gree Pular 24', 'Pular', 'Uy', 24000, 50, 70, 7200000, 'Tejamkor narxdagi model - Oddiy On/Off boshqaruv - O''zbekiston issig''ida +53 darajagacha ishlaydi', 5);

