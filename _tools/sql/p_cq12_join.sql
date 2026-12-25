-- @setup: shop
SELECT Product.Product_code,
       Product_Name, Quantity
FROM Product, Inventory
WHERE Product.Product_code =
      Inventory.Product_code
  AND Quantity < 10;
