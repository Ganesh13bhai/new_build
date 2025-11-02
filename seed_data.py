# backend/seed_data.py

# This file stores all our default product data.
# We can easily add or change items here.
# Note: 'seller_id' and 'seller_name' will be added automatically
# by the seeder in main.py.


# Helper to create placeholder URLs

# Real product image URLs mapping
productImages = {
    "Premium Dairy Feed (20% Protein)": "https://5.imimg.com/data5/SELLER/Default/2022/3/MY/FO/LM/148946766/milk-force-20-nutritionally-balanced-cattle-feed-500x500.jpg", 
    "Standard Dairy Feed": "https://5.imimg.com/data5/ANDROID/Default/2023/2/DP/IF/DI/118320489/product-jpeg-500x500.jpg",
    "Calf Starter Feed": "https://5.imimg.com/data5/SELLER/Default/2023/9/346/18/109/11797305/calf-starter-premium-cattle-feed-500x500.jpeg",
    "Dairy Concentrate (40%)": "https://afcsal.com/wp-content/uploads/2021/04/BOVINE-LACTATION-40KG-BAG-800x800.jpg",
    "Broiler Starter Mash": "https://5.imimg.com/data5/SELLER/Default/2023/1/KM/LG/XU/4819711/broiler-starter-crumb-500x500.jpg",
    "Broiler Finisher Pellets": "https://5.imimg.com/data5/SELLER/Default/2023/1/KM/LG/XU/4819711/broiler-finisher-pellet-500x500.jpg",
    "Layer Mash (Phase 1)": "https://5.imimg.com/data5/SELLER/Default/2023/8/335/20/150/201202868/layer-feed-phase-1-500x500.jpg",
    "Poultry Concentrate (35%)": "https://www.deheus.co.ke/media/1nknbbx0/broiler-concentrate-kbc-30-35-sa-packshot-kenya-de-heus.png",
    "Goat Feed Pellets": "https://www.adilaid.com/images/thumbs/001/0018596_adilaid-goat-pellets-25kg_510.jpeg",
    "Sheep & Lamb Feed": "https://5.imimg.com/data5/SELLER/Default/2021/11/UP/TA/YR/6817281/lamb-feed-500x500.jpg",
    "Maize (Cattle Grade)": "https://5.imimg.com/data5/SELLER/Default/2023/1/VM/LF/EM/3831395/natural-maize-cattle-feed-500x500.jpg",
    "De-Oiled Rice Bran (DORB)": "https://5.imimg.com/data5/SELLER/Default/2023/8/338/92/79/11790432/de-oiled-rice-bran-dorb-500x500.jpg",
    "Mustard Oil Cake (Sarso Khali)": "https://5.imimg.com/data5/SELLER/Default/2023/4/302/100/77/84705505/mustard-oil-cake-500x500.jpg",
    "Cottonseed Oil Cake": "https://5.imimg.com/data5/SELLER/Default/2023/7/325/117/89/9103847/cottonseed-oil-cake-500x500.jpg",
    "Soybean Meal": "https://5.imimg.com/data5/SELLER/Default/2023/5/308/81/154/42831818/soybean-meal-500x500.jpg",
    "Wheat Bran": "https://5.imimg.com/data5/SELLER/Default/2023/11/359/16/94/19154426/wheat-bran-cattle-feed-500x500.jpg",
    "Groundnut Cake (Mungfali Khali)": "https://5.imimg.com/data5/SELLER/Default/2023/9/341/39/108/88836511/groundnut-oil-cake-500x500.jpg",
    "Mineral Mixture": "https://5.imimg.com/data5/SELLER/Default/2023/8/335/35/154/88562165/livestock-mineral-mixture-500x500.jpg",
    "Calcium Liquid Supplement": "https://5.imimg.com/data5/SELLER/Default/2023/7/323/34/83/88907728/veterinary-calcium-liquid-supplement-500x500.jpg",
    "Toxin Binder": "https://5.imimg.com/data5/SELLER/Default/2022/10/PF/DM/BV/14358897/toxin-binder-animal-feed-500x500.jpg",
    "Bypass Fat (Rumen Safe)": "https://refitanimalcare.in/wp-content/uploads/2021/08/Rumo-Fat-25-Kg-Bag.jpg",
    "Molasses (Sugarcane)": "https://5.imimg.com/data5/SELLER/Default/2023/10/352/40/121/11956555/sugarcane-molasses-for-animal-feed-products-500x500.jpg",
    "Salt Lick Block": "httpsimg://m.media-amazon.com/images/I/718tIp8-M+L.jpg",
    "Floating Fish Feed (28% Protein)": "https://5.imimg.com/data5/SELLER/Default/2023/1/DB/UI/XW/11252128/floating-fish-feed-500x500.jpg",
    "Sinking Fish Feed (Shrimp)": "https://5.imimg.com/data5/SELLER/Default/2023/1/YU/QO/GQ/37190393/sinking-fish-feed-500x500.jpg",
}

def get_image_url(name):
    return productImages.get(name, "https://placehold.co/600x400/EEE/333?text=No+Image")

all_products = [
    # --- Dairy Cattle Feed ---
    {
        "name": "Premium Dairy Feed (20% Protein)",
        "description": "High-quality balanced feed for high-yield dairy cattle.",
        "price": 1450,
        "wholesale_price": 1320,
        "unit": "/50kg bag",
        "category": "dairy",
        "stock": 100,
        # "image_url": get_image_url("Premium Dairy Feed (20% Protein)")
    },
    {
        "name": "Standard Dairy Feed",
        "description": "Cost-effective daily feed for maintenance of dairy cattle.",
        "price": 1200,
        "wholesale_price": 1100,
        "unit": "/50kg bag",
        "category": "dairy",
        "stock": 100,
        # "image_url": get_image_url("Standard Dairy Feed")
    },
    {
        "name": "Calf Starter Feed",
        "description": "Medicated feed for young calves to promote healthy growth.",
        "price": 1600,
        "wholesale_price": 1500,
        "unit": "/50kg bag",
        "category": "dairy",
        "stock": 100,
        # "image_url": get_image_url("Calf Starter Feed")
    },
    {
        "name": "Dairy Concentrate (40%)",
        "description": "High-protein concentrate to mix with local grains.",
        "price": 2800,
        "wholesale_price": 2650,
        "unit": "/50kg bag",
        "category": "dairy",
        "stock": 100,
        # "image_url": get_image_url("Dairy Concentrate (40%)")
    },
    # --- Poultry Feed ---
    {
        "name": "Broiler Starter Mash",
        "description": "High-protein (22%) mash for broiler chicks (0-2 weeks).",
        "price": 2100,
        "wholesale_price": 1950,
        "unit": "/50kg bag",
        "category": "poultry",
        "stock": 100,
        "image_url": get_image_url("Broiler Starter Mash")
    },
    {
        "name": "Broiler Finisher Pellets",
        "description": "Complete feed for broilers (3 weeks to market).",
        "price": 1900,
        "wholesale_price": 1780,
        "unit": "/50kg bag",
        "category": "poultry",
        "stock": 100,
        "image_url": get_image_url("Broiler Finisher Pellets")
    },
    {
        "name": "Layer Mash (Phase 1)",
        "description": "For laying hens to improve egg production and shell quality.",
        "price": 1850,
        "wholesale_price": 1750,
        "unit": "/50kg bag",
        "category": "poultry",
        "stock": 100,
        "image_url": get_image_url("Layer Mash (Phase 1)")
    },
    {
        "name": "Poultry Concentrate (35%)",
        "description": "Mix with maize to create your own broiler or layer feed.",
        "price": 3100,
        "wholesale_price": 2950,
        "unit": "/50kg bag",
        "category": "poultry",
        "stock": 100,
        "image_url": get_image_url("Poultry Concentrate (35%)")
    },
    # --- Goat & Sheep Feed ---
    {
        "name": "Goat Feed Pellets",
        "description": "Balanced nutrition for all breeds of goats.",
        "price": 1300,
        "wholesale_price": 1200,
        "unit": "/40kg bag",
        "category": "goats",
        "stock": 100,
        "image_url": get_image_url("Goat Feed Pellets")
    },
    {
        "name": "Sheep & Lamb Feed",
        "description": "High-energy feed for sheep and lambs, with minerals.",
        "price": 1350,
        "wholesale_price": 1250,
        "unit": "/40kg bag",
        "category": "sheep",
        "stock": 100,
        "image_url": get_image_url("Sheep & Lamb Feed")
    },
    # --- Raw Materials (Indian Market) ---
    {
        "name": "Maize (Cattle Grade)",
        "description": "Whole yellow maize, high energy source. Sourced from Andhra Pradesh.",
        "price": 2200,
        "wholesale_price": 2050,
        "unit": "/100kg (1 Quintal)",
        "category": "raw_materials",
        "stock": 100,
        "image_url": get_image_url("Maize (Cattle Grade)")
    },
    {
        "name": "De-Oiled Rice Bran (DORB)",
        "description": "High-quality DORB, excellent for cattle feed mix.",
        "price": 1300,
        "wholesale_price": 1150,
        "unit": "/50kg bag",
        "category": "raw_materials",
        "stock": 100,
        "image_url": get_image_url("De-Oiled Rice Bran (DORB)")
    },
    {
        "name": "Mustard Oil Cake (Sarso Khali)",
        "description": "Cold-pressed mustard cake, high in protein (36%).",
        "price": 2800,
        "wholesale_price": 2650,
        "unit": "/50kg bag",
        "category": "raw_materials",
        "stock": 100,
        "image_url": get_image_url("Mustard Oil Cake (Sarso Khali)")
    },
    {
        "name": "Cottonseed Oil Cake",
        "description": "Good source of protein and fat for dairy cattle.",
        "price": 2400,
        "wholesale_price": 2250,
        "unit": "/50kg bag",
        "category": "raw_materials",
        "stock": 100,
        "image_url": get_image_url("Cottonseed Oil Cake")
    },
    {
        "name": "Soybean Meal",
        "description": "High protein (46%) soybean meal for all livestock.",
        "price": 3800,
        "wholesale_price": 3650,
        "unit": "/50kg bag",
        "category": "raw_materials",
        "stock": 100,
        "image_url": get_image_url("Soybean Meal")
    },
    {
        "name": "Wheat Bran",
        "description": "Standard wheat bran for use in custom feed mixes.",
        "price": 1100,
        "wholesale_price": 1000,
        "unit": "/50kg bag",
        "category": "raw_materials",
        "stock": 100,
        "image_url": get_image_url("Wheat Bran")
    },
    {
        "name": "Groundnut Cake (Mungfali Khali)",
        "description": "High-protein (45%) groundnut oil cake.",
        "price": 4200,
        "wholesale_price": 4000,
        "unit": "/50kg bag",
        "category": "raw_materials",
        "stock": 100,
        "image_url": get_image_url("Groundnut Cake (Mungfali Khali)")
    },
    # --- Supplements ---
    {
        "name": "Mineral Mixture",
        "description": "Chelated mineral mixture with vitamins for all livestock.",
        "price": 150,
        "wholesale_price": 130,
        "unit": "/1kg Pouch",
        "category": "supplements",
        "stock": 100,
        "image_url": get_image_url("Mineral Mixture")
    },
    {
        "name": "Calcium Liquid Supplement",
        "description": "High-potency calcium and phosphorus liquid (5 Litre).",
        "price": 750,
        "wholesale_price": 700,
        "unit": "/5 Litre Can",
        "category": "supplements",
        "stock": 100,
        "image_url": get_image_url("Calcium Liquid Supplement")
    },
    {
        "name": "Toxin Binder",
        "description": "Broad-spectrum toxin binder to prevent mycotoxicosis.",
        "price": 220,
        "wholesale_price": 200,
        "unit": "/1kg Pouch",
        "category": "supplements",
        "stock": 100,
        "image_url": get_image_url("Toxin Binder")
    },
    {
        "name": "Bypass Fat (Rumen Safe)",
        "description": "High-energy bypass fat to increase milk fat percentage.",
        "price": 1800,
        "wholesale_price": 1700,
        "unit": "/25kg bag",
        "category": "supplements",
        "stock": 100,
        "image_url": get_image_url("Bypass Fat (Rumen Safe)")
    },
    {
        "name": "Molasses (Sugarcane)",
        "description": "Liquid sugarcane molasses, excellent energy source and binder.",
        "price": 800,
        "wholesale_price": 720,
        "unit": "/20kg Can",
        "category": "supplements",
        "stock": 100,
        "image_url": get_image_url("Molasses (Sugarcane)")
    },
    {
        "name": "Salt Lick Block",
        "description": "Himalayan pink salt lick block with minerals for cattle.",
        "price": 900,
        "wholesale_price": 800,
        "unit": "/5kg Block",
        "category": "supplements",
        "stock": 100,
        "image_url": get_image_url("Salt Lick Block")
    },
    # --- Fish Feed ---
    {
        "name": "Floating Fish Feed (28% Protein)",
        "description": "Balanced feed for carp, tilapia, and other freshwater fish.",
        "price": 2900,
        "wholesale_price": 2750,
        "unit": "/40kg bag",
        "category": "fish",
        "stock": 100,
        "image_url": get_image_url("Floating Fish Feed (28% Protein)")
    },
    {
        "name": "Sinking Fish Feed (Shrimp)",
        "description": "High-nutrition sinking feed for shrimp and prawns.",
        "price": 3500,
        "wholesale_price": 3350,
        "unit": "/25kg bag",
        "category": "fish",
        "stock": 100,
        "image_url": get_image_url("Sinking Fish Feed (Shrimp)")
    },
]
