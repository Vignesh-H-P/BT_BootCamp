
total_land = 80
segments = 5
land_per_crop = total_land / segments 

tomato_30 = 0.30 * land_per_crop * 10 * 1000 
tomato_70 = 0.70 * land_per_crop * 12 * 1000  
tomato_sales = (tomato_30 + tomato_70) * 7

potato_sales = land_per_crop * 10 * 1000 * 20

cabbage_sales = land_per_crop * 14 * 1000 * 24

sunflower_sales = land_per_crop * 0.7 * 1000 * 200

sugarcane_sales = land_per_crop * 45 * 4000

total_sales = (tomato_sales + potato_sales +
               cabbage_sales + sunflower_sales +
               sugarcane_sales)

chemical_free_sales = (tomato_sales +
                        potato_sales +
                        cabbage_sales +
                        sunflower_sales)

print("Overall sales from 80 acres: Rs.", int(total_sales))
print("Chemical-free sales after 11 months: Rs.", int(chemical_free_sales))
