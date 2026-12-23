-- CQ12: Product and Inventory
CREATE TABLE Product (
    Product_code TEXT PRIMARY KEY,
    Product_Name TEXT
);
INSERT INTO Product VALUES ('01', 'Book'), ('02', 'Pencil'), ('03', 'Eraser');
CREATE TABLE Inventory (
    Product_code TEXT PRIMARY KEY REFERENCES Product (Product_code),
    Quantity     INTEGER
);
INSERT INTO Inventory VALUES ('01', 10), ('02', 3), ('03', 3);
