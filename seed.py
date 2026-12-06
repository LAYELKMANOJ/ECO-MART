from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from database.models import (
    Address,
    Banner,
    Category,
    ContactMessage,
    Coupon,
    Order,
    OrderItem,
    Payment,
    Product,
    ProductImage,
    Review,
    User,
    db,
)
from utils.image_generator import ensure_generated_assets

CATEGORIES_DATA = [
    {
        "name": "Eco-Friendly Essentials",
        "slug": "eco-friendly-essentials",
        "description": "Everyday plastic-free swaps including insulated bottles, bamboo toothbrushes, canvas bags, and stainless steel lunch boxes.",
        "icon": "fa-bottle-water",
        "image_url": "/static/images/categories/essentials.jpg",
        "display_order": 1,
        "motif": "bottle",
    },
    {
        "name": "Sustainable Fashion",
        "slug": "sustainable-fashion",
        "description": "Ethically crafted organic cotton tees, hemp apparel, and recycled cork footwear designed for circular comfort.",
        "icon": "fa-shirt",
        "image_url": "/static/images/categories/fashion.jpg",
        "display_order": 2,
        "motif": "tshirt",
    },
    {
        "name": "Stationery",
        "slug": "stationery",
        "description": "Recycled kraft notebooks, plantable seed pens, tree-free sugarcane paper, and eco desk organizers.",
        "icon": "fa-pen-nib",
        "image_url": "/static/images/categories/stationery.jpg",
        "display_order": 3,
        "motif": "notebook",
    },
    {
        "name": "Home & Kitchen",
        "slug": "home-and-kitchen",
        "description": "Handcrafted bamboo utensils, borosilicate glass containers, beeswax wraps, and plant-based home cleaners.",
        "icon": "fa-kitchen-set",
        "image_url": "/static/images/categories/home-kitchen.jpg",
        "display_order": 4,
        "motif": "utensils",
    },
    {
        "name": "Personal Care",
        "slug": "personal-care",
        "description": "Zero-waste cold-pressed soaps, organic botanical skincare, solid shampoo bars, and bamboo grooming tools.",
        "icon": "fa-spa",
        "image_url": "/static/images/categories/personal-care.jpg",
        "display_order": 5,
        "motif": "soap",
    },
    {
        "name": "Gardening",
        "slug": "gardening",
        "description": "Heirloom herb seed kits, biodegradable coir pots, ash-wood hand tools, and terracotta kitchen composters.",
        "icon": "fa-seedling",
        "image_url": "/static/images/categories/gardening.jpg",
        "display_order": 6,
        "motif": "gardening",
    },
]

PRODUCTS_DATA = [
    # 1. Eco-Friendly Essentials
    {
        "category_slug": "eco-friendly-essentials",
        "name": "Insulated Copper-Lined Bamboo Water Bottle (750ml)",
        "slug": "insulated-bamboo-water-bottle-750ml",
        "brand": "TerraSip",
        "sku": "ECO-ESS-001",
        "short_description": "Double-wall 304 stainless steel flask wrapped in sustainably harvested bamboo.",
        "description": "Keep beverages hot for 12 hours or chilled for 24 hours without single-use plastic bottles. Crafted with BPA-free food-grade stainless steel, copper insulation lining, and an FSC-certified bamboo outer sleeve.",
        "price": 1199.00,
        "discount_price": 899.00,
        "stock_quantity": 45,
        "eco_score": 94,
        "sustainability_info": "FSC-certified bamboo sleeve paired with 100% recyclable 304 stainless steel. Zero BPA or inner epoxy coatings.",
        "reusable_benefits": "Replaces an estimated 300+ single-use plastic water bottles over one year of daily commuting.",
        "plastic_saved_grams": 1200,
        "tags": "reusable, bottle, zero-waste, bpa-free, travel",
        "is_featured": True,
        "is_bestseller": True,
        "is_new_arrival": False,
        "sales_count": 142,
        "motif": "bottle",
    },
    {
        "category_slug": "eco-friendly-essentials",
        "name": "Organic Moso Bamboo Toothbrush (Pack of 4)",
        "slug": "organic-moso-bamboo-toothbrush-pack-4",
        "brand": "PureRoot",
        "sku": "ECO-ESS-002",
        "short_description": "Biodegradable ergonomic bamboo handles with charcoal-infused soft bristles.",
        "description": "A full year's family supply of naturally antimicrobial Moso bamboo toothbrushes. Packaged in plastic-free recycled kraft paper sleeves with soft BPA-free castor-bean bristles.",
        "price": 399.00,
        "discount_price": 299.00,
        "stock_quantity": 80,
        "eco_score": 92,
        "sustainability_info": "Moso bamboo grows rapidly without pesticides or irrigation and decomposes naturally in home compost after bristle removal.",
        "reusable_benefits": "Eliminates 4 conventional virgin-plastic toothbrushes that persist in landfills for centuries.",
        "plastic_saved_grams": 180,
        "tags": "bamboo, toothbrush, oral-care, compostable, pack",
        "is_featured": False,
        "is_bestseller": True,
        "is_new_arrival": False,
        "sales_count": 215,
        "motif": "toothbrush",
    },
    {
        "category_slug": "eco-friendly-essentials",
        "name": "Organic Canvas Tote & Mesh Produce Bags (Set of 5)",
        "slug": "organic-canvas-tote-produce-bags-set-5",
        "brand": "WeaveEarth",
        "sku": "ECO-ESS-003",
        "short_description": "Heavyweight 12oz organic cotton tote with 4 washable mesh grocery bags.",
        "description": "Built for farmers' markets and everyday grocery hauls. Includes one reinforced shoulder tote with interior bottle sleeve and four breathable organic cotton mesh produce pouches.",
        "price": 749.00,
        "discount_price": 599.00,
        "stock_quantity": 62,
        "eco_score": 95,
        "sustainability_info": "Unbleached GOTS-certified organic cotton woven without synthetic dyes or optical brighteners.",
        "reusable_benefits": "One set can replace up to 500 single-use plastic grocery and produce bags.",
        "plastic_saved_grams": 1500,
        "tags": "cloth bag, tote, grocery, organic cotton, plastic-free",
        "is_featured": True,
        "is_bestseller": False,
        "is_new_arrival": False,
        "sales_count": 98,
        "motif": "tote",
    },
    {
        "category_slug": "eco-friendly-essentials",
        "name": "Leakproof Stainless Steel Bento Lunch Box (1200ml)",
        "slug": "leakproof-stainless-steel-bento-lunch-box",
        "brand": "TerraSip",
        "sku": "ECO-ESS-004",
        "short_description": "3-compartment stainless steel lunch carrier with bamboo lid and elastic strap.",
        "description": "Durable, dishwasher-safe stainless steel meal prep container featuring movable dividers, a food-grade silicone seal, and a bamboo lid that doubles as a clean prep board.",
        "price": 1499.00,
        "discount_price": 1199.00,
        "stock_quantity": 34,
        "eco_score": 91,
        "sustainability_info": "Made from 85% recycled food-grade 304 stainless steel and sustainably managed bamboo.",
        "reusable_benefits": "Replaces disposable takeaway containers and plastic cling film for daily office or campus lunches.",
        "plastic_saved_grams": 950,
        "tags": "lunch box, bento, stainless steel, zero-waste, office",
        "is_featured": True,
        "is_bestseller": False,
        "is_new_arrival": True,
        "sales_count": 64,
        "motif": "lunchbox",
    },
    # 2. Sustainable Fashion
    {
        "category_slug": "sustainable-fashion",
        "name": "100% GOTS Organic Cotton Crewneck T-Shirt",
        "slug": "gots-organic-cotton-crewneck-tshirt",
        "brand": "KoraLoom",
        "sku": "ECO-FASH-001",
        "short_description": "Ultra-soft 210 GSM combed organic cotton tee dyed with low-impact botanical pigments.",
        "description": "Breathable everyday crewneck crafted in a solar-powered Fair Trade facility. Uses rainwater-fed organic cotton that requires 88% less water than conventional cotton.",
        "price": 999.00,
        "discount_price": 799.00,
        "stock_quantity": 54,
        "eco_score": 89,
        "sustainability_info": "GOTS & Fair Trade certified; dyed with OEKO-TEX approved herbal and mineral pigments.",
        "reusable_benefits": "100% biodegradable natural fiber with zero polyester microplastic shedding in laundry.",
        "plastic_saved_grams": 280,
        "tags": "t-shirt, organic cotton, apparel, fair trade, zero-microplastic",
        "is_featured": True,
        "is_bestseller": True,
        "is_new_arrival": False,
        "sales_count": 130,
        "motif": "tshirt",
    },
    {
        "category_slug": "sustainable-fashion",
        "name": "Hemp & Organic Cotton Relaxed Everyday Overshirt",
        "slug": "hemp-organic-cotton-relaxed-overshirt",
        "brand": "KoraLoom",
        "sku": "ECO-FASH-002",
        "short_description": "55% wild Himalayan hemp, 45% organic cotton breathable layer with coconut-shell buttons.",
        "description": "Naturally thermoregulating and UV-resistant overshirt that softens with every wash. Finished with upcycled coconut-shell buttons and double-stitched seams for longevity.",
        "price": 2299.00,
        "discount_price": 1849.00,
        "stock_quantity": 28,
        "eco_score": 93,
        "sustainability_info": "Hemp enriches soil health and sequesters CO2 while requiring zero chemical herbicides.",
        "reusable_benefits": "Replaces synthetic polyester outerwear and sheds zero synthetic microfibers.",
        "plastic_saved_grams": 420,
        "tags": "hemp, clothing, overshirt, slow fashion, natural",
        "is_featured": False,
        "is_bestseller": False,
        "is_new_arrival": True,
        "sales_count": 41,
        "motif": "overshirt",
    },
    {
        "category_slug": "sustainable-fashion",
        "name": "Recycled Ocean-Plastic & Natural Cork Sneakers",
        "slug": "recycled-ocean-plastic-cork-sneakers",
        "brand": "SoleVerde",
        "sku": "ECO-FASH-003",
        "short_description": "Lightweight breathable knit sneakers woven from upcycled PET bottles on a natural cork footbed.",
        "description": "Each pair repurposes approximately 11 marine-bound plastic bottles into a flexible, moisture-wicking knit upper paired with FSC-harvested cork insoles and natural tree-rubber outsoles.",
        "price": 3499.00,
        "discount_price": 2899.00,
        "stock_quantity": 19,
        "eco_score": 88,
        "sustainability_info": "Uppers spun from 100% recycled post-consumer ocean plastic with bio-based natural rubber soles.",
        "reusable_benefits": "Diverts ~350g of plastic bottles from coastal ecosystems per pair manufactured.",
        "plastic_saved_grams": 350,
        "tags": "footwear, sneakers, recycled, vegan, cork",
        "is_featured": True,
        "is_bestseller": False,
        "is_new_arrival": True,
        "sales_count": 53,
        "motif": "sneakers",
    },
    {
        "category_slug": "sustainable-fashion",
        "name": "Handwoven Khadi & Organic Linen Wrap Scarf",
        "slug": "handwoven-khadi-organic-linen-scarf",
        "brand": "WeaveEarth",
        "sku": "ECO-FASH-004",
        "short_description": "Artisan-loomed lightweight scarf made using zero-electricity handspinning.",
        "description": "Crafted by rural weaver cooperatives using handspun khadi cotton and Belgian flax linen. Naturally airy for warm days and cozy for cool evenings.",
        "price": 899.00,
        "discount_price": None,
        "stock_quantity": 36,
        "eco_score": 96,
        "sustainability_info": "Zero grid electricity consumed during spinning and weaving; 100% biodegradable natural fibers.",
        "reusable_benefits": "Supports circular artisan textiles instead of fast-fashion acrylic accessories.",
        "plastic_saved_grams": 220,
        "tags": "khadi, scarf, handwoven, linen, artisan",
        "is_featured": False,
        "is_bestseller": False,
        "is_new_arrival": False,
        "sales_count": 37,
        "motif": "scarf",
    },
    # 3. Stationery
    {
        "category_slug": "stationery",
        "name": "100% Recycled Kraft Hardcover Notebook (A5, Set of 2)",
        "slug": "recycled-kraft-hardcover-notebook-set-2",
        "brand": "LeafNote",
        "sku": "ECO-STAT-001",
        "short_description": "192 ruled & dotted pages made from 100% post-consumer recycled unbleached paper.",
        "description": "Lay-flat thread-bound A5 notebooks ideal for lecture notes, journaling, and sketches. Printed with soy-based inks and bound with zero virgin wood pulp.",
        "price": 499.00,
        "discount_price": 399.00,
        "stock_quantity": 95,
        "eco_score": 94,
        "sustainability_info": "100% post-consumer recycled paper; chlorine-free bleaching and vegetable soy inks.",
        "reusable_benefits": "Avoids plastic-laminated covers and virgin tree-pulp stationery.",
        "plastic_saved_grams": 160,
        "tags": "notebook, recycled paper, stationery, journal, college",
        "is_featured": True,
        "is_bestseller": True,
        "is_new_arrival": False,
        "sales_count": 184,
        "motif": "notebook",
    },
    {
        "category_slug": "stationery",
        "name": "Plantable Seed Paper & Bamboo Ballpoint Pens (Pack of 6)",
        "slug": "plantable-seed-bamboo-pens-pack-6",
        "brand": "LeafNote",
        "sku": "ECO-STAT-002",
        "short_description": "Refillable bamboo & recycled paper pens embedded with basil and marigold seeds.",
        "description": "Write smoothly with low-VOC archival blue & black ink. Once the refill finishes, swap in a new cartridge or plant the biodegradable seed capsule end in soil.",
        "price": 299.00,
        "discount_price": 249.00,
        "stock_quantity": 110,
        "eco_score": 91,
        "sustainability_info": "92% biodegradable body constructed from rolled recycled kraft paper and Moso bamboo.",
        "reusable_benefits": "Replaces 6 disposable plastic click pens while growing backyard herbs.",
        "plastic_saved_grams": 120,
        "tags": "pens, plantable, bamboo, stationery, zero-waste",
        "is_featured": False,
        "is_bestseller": True,
        "is_new_arrival": False,
        "sales_count": 167,
        "motif": "pens",
    },
    {
        "category_slug": "stationery",
        "name": "Tree-Free Sugarcane Bagasse Copy & Craft Paper (250 Sheets)",
        "slug": "tree-free-sugarcane-bagasse-paper-250",
        "brand": "LeafNote",
        "sku": "ECO-STAT-003",
        "short_description": "80 GSM bright smooth A4 paper crafted from upcycled agricultural sugarcane waste.",
        "description": "Printer-ready A4 sheets derived from agro-waste bagasse fibers left after sugar extraction. Zero trees cut, acid-free, and suitable for laser/inkjet printing and assignments.",
        "price": 449.00,
        "discount_price": None,
        "stock_quantity": 70,
        "eco_score": 95,
        "sustainability_info": "Made from 100% agricultural residue bagasse with elemental chlorine-free processing.",
        "reusable_benefits": "Prevents agricultural stubble burning and reduces plastic-wrapped paper packaging.",
        "plastic_saved_grams": 140,
        "tags": "paper, tree-free, bagasse, a4, printing",
        "is_featured": False,
        "is_bestseller": False,
        "is_new_arrival": True,
        "sales_count": 52,
        "motif": "paper",
    },
    {
        "category_slug": "stationery",
        "name": "Recycled Kraft Document Folders & Desk Organizer (Set of 4)",
        "slug": "recycled-kraft-document-folders-set-4",
        "brand": "LeafNote",
        "sku": "ECO-STAT-004",
        "short_description": "Sturdy 400 GSM recycled paperboard expanding folders with natural cotton twine closures.",
        "description": "Organize project reports, certificates, and lecture handouts without PVC plastic sleeves or polypropylene binders. Features reinforced brass-free folded corners.",
        "price": 379.00,
        "discount_price": 319.00,
        "stock_quantity": 48,
        "eco_score": 90,
        "sustainability_info": "Constructed entirely from recycled greyboard and kraft fibers with natural cotton tie.",
        "reusable_benefits": "Direct replacement for 4 PVC plastic document folders.",
        "plastic_saved_grams": 240,
        "tags": "folders, organizer, recycled, office, plastic-free",
        "is_featured": False,
        "is_bestseller": False,
        "is_new_arrival": False,
        "sales_count": 46,
        "motif": "folder",
    },
    # 4. Home & Kitchen
    {
        "category_slug": "home-and-kitchen",
        "name": "Handcrafted Bamboo Cooking & Serving Utensils (6-Piece Set)",
        "slug": "handcrafted-bamboo-cooking-utensils-6-piece",
        "brand": "HearthEco",
        "sku": "ECO-HOME-001",
        "short_description": "Heat-resistant, non-scratch slotted spoon, turner, spatula, tongs & holder.",
        "description": "Sustainably carved from single-piece seasoned bamboo without glues or synthetic lacquers. Gentle on cast iron and ceramic cookware, finished with organic coconut oil.",
        "price": 799.00,
        "discount_price": 649.00,
        "stock_quantity": 42,
        "eco_score": 93,
        "sustainability_info": "100% solid Moso bamboo sealed with food-grade cold-pressed coconut oil.",
        "reusable_benefits": "Eliminates nylon and silicone-coated plastic spatulas that leach microplastics under heat.",
        "plastic_saved_grams": 380,
        "tags": "bamboo utensils, kitchen, cooking, plastic-free, wooden",
        "is_featured": True,
        "is_bestseller": True,
        "is_new_arrival": False,
        "sales_count": 124,
        "motif": "utensils",
    },
    {
        "category_slug": "home-and-kitchen",
        "name": "Borosilicate Glass Storage Containers with Bamboo Lids (Set of 4)",
        "slug": "borosilicate-glass-containers-bamboo-lids-4",
        "brand": "HearthEco",
        "sku": "ECO-HOME-002",
        "short_description": "Thermal-shock resistant oven-safe glass containers with airtight silicone seals.",
        "description": "Store pantry grains, leftovers, and meal prep safely without staining or plastic odors. Includes 4 nested sizes (400ml to 1200ml) with sustainably sourced bamboo lids.",
        "price": 1799.00,
        "discount_price": 1449.00,
        "stock_quantity": 8,  # Deliberately low stock so admin low-stock alert shows immediately!
        "eco_score": 90,
        "sustainability_info": "Infinitely recyclable borosilicate glass paired with renewable bamboo tops.",
        "reusable_benefits": "Replaces brittle plastic tupperware boxes and single-use zip bags.",
        "plastic_saved_grams": 850,
        "tags": "containers, glass, storage, bamboo lid, kitchen",
        "is_featured": True,
        "is_bestseller": False,
        "is_new_arrival": False,
        "sales_count": 88,
        "motif": "glass",
    },
    {
        "category_slug": "home-and-kitchen",
        "name": "Plant-Based Citrus & Neem Refillable Surface Cleaner Kit",
        "slug": "plant-based-citrus-neem-cleaner-kit",
        "brand": "PureRoot",
        "sku": "ECO-HOME-003",
        "short_description": "Amber glass spray bottle plus 3 biodegradable dissolvable cleaning concentrate pods.",
        "description": "Cut grease and sanitize kitchen counters naturally with cold-pressed lemon peel enzymes and neem extract. Simply drop one pod into warm water and reuse the bottle forever.",
        "price": 599.00,
        "discount_price": 479.00,
        "stock_quantity": 56,
        "eco_score": 92,
        "sustainability_info": "Biodegradable plant surfactants free of chlorine, ammonia, phosphates, and synthetic fragrances.",
        "reusable_benefits": "One refill kit eliminates 3 single-use HDPE trigger spray bottles.",
        "plastic_saved_grams": 320,
        "tags": "cleaner, refillable, zero-waste, non-toxic, home",
        "is_featured": False,
        "is_bestseller": False,
        "is_new_arrival": True,
        "sales_count": 69,
        "motif": "cleaner",
    },
    {
        "category_slug": "home-and-kitchen",
        "name": "Organic Beeswax Reusable Food Wraps (Assorted 4-Pack)",
        "slug": "organic-beeswax-reusable-food-wraps-4",
        "brand": "HearthEco",
        "sku": "ECO-HOME-004",
        "short_description": "Washable organic cotton infused with ethically harvested beeswax, pine rosin & jojoba oil.",
        "description": "Naturally self-adhesive wraps that mold around bowls, cut fruit, sandwiches, and herbs using the warmth of your hands. Rinse in cool water and reuse for up to 12 months.",
        "price": 549.00,
        "discount_price": 449.00,
        "stock_quantity": 40,
        "eco_score": 96,
        "sustainability_info": "100% compostable cotton, ethical apiary beeswax, and organic jojoba oil.",
        "reusable_benefits": "Replaces rolls of single-use plastic cling wrap and aluminum foil.",
        "plastic_saved_grams": 460,
        "tags": "beeswax wrap, kitchen, compostable, food wrap, plastic-free",
        "is_featured": False,
        "is_bestseller": False,
        "is_new_arrival": False,
        "sales_count": 77,
        "motif": "beeswax",
    },
    # 5. Personal Care
    {
        "category_slug": "personal-care",
        "name": "Cold-Pressed Lavender & Charcoal Natural Soap Trio",
        "slug": "cold-pressed-lavender-charcoal-soap-trio",
        "brand": "BotanicaPure",
        "sku": "ECO-CARE-001",
        "short_description": "Three 100g small-batch soaps crafted with shea butter, activated charcoal & essential oils.",
        "description": "Gentle, creamy lather made by traditional cold-process saponification to retain natural glycerin. Free from SLS, parabens, palm oil, and plastic wrap.",
        "price": 549.00,
        "discount_price": 449.00,
        "stock_quantity": 64,
        "eco_score": 94,
        "sustainability_info": "100% palm-oil-free botanical oils wrapped in FSC-certified seed-embedded paper.",
        "reusable_benefits": "Replaces 3 plastic liquid body-wash bottles (~180g plastic packaging avoided).",
        "plastic_saved_grams": 180,
        "tags": "natural soap, vegan, cold-pressed, zero-waste, skincare",
        "is_featured": True,
        "is_bestseller": True,
        "is_new_arrival": False,
        "sales_count": 156,
        "motif": "soap",
    },
    {
        "category_slug": "personal-care",
        "name": "Organic Rosehip & Aloe Vera Botanical Face Serum (30ml)",
        "slug": "organic-rosehip-aloe-botanical-face-serum",
        "brand": "BotanicaPure",
        "sku": "ECO-CARE-002",
        "short_description": "Cold-extracted Himalayan rosehip, squalane & soothing aloe in UV-protected amber glass.",
        "description": "Lightweight daily hydration rich in antioxidants and essential fatty acids. Formulated without silicones, synthetic perfumes, or microplastic thickeners.",
        "price": 899.00,
        "discount_price": 749.00,
        "stock_quantity": 7,  # Low stock sample
        "eco_score": 89,
        "sustainability_info": "Certified organic botanical extracts bottled in recyclable UV-amber glass with aluminum cap.",
        "reusable_benefits": "Refill-ready glass dropper bottle avoids non-recyclable multilayer skincare tubes.",
        "plastic_saved_grams": 95,
        "tags": "skincare, organic, serum, cruelty-free, glass bottle",
        "is_featured": False,
        "is_bestseller": False,
        "is_new_arrival": True,
        "sales_count": 61,
        "motif": "serum",
    },
    {
        "category_slug": "personal-care",
        "name": "Zero-Waste Argan & Rosemary Solid Shampoo Bar (85g)",
        "slug": "zero-waste-argan-rosemary-shampoo-bar",
        "brand": "BotanicaPure",
        "sku": "ECO-CARE-003",
        "short_description": "Concentrated pH-balanced solid bar delivering 60-75 washes without a drop of plastic.",
        "description": "Enriched with Moroccan argan oil, rosemary hydrosol, and gentle coconut cleansers to nourish scalp and hair without sulfates or plastic bottles.",
        "price": 429.00,
        "discount_price": 349.00,
        "stock_quantity": 72,
        "eco_score": 97,
        "sustainability_info": "Waterless concentrated formula lowers shipping emissions by ~80% vs liquid shampoos.",
        "reusable_benefits": "One bar replaces up to 3 standard 250ml plastic shampoo bottles.",
        "plastic_saved_grams": 210,
        "tags": "shampoo bar, zero-waste, haircare, travel-friendly, vegan",
        "is_featured": True,
        "is_bestseller": True,
        "is_new_arrival": False,
        "sales_count": 192,
        "motif": "shampoo",
    },
    {
        "category_slug": "personal-care",
        "name": "Plastic-Free Bamboo & Brass Safety Razor + 10 Blades",
        "slug": "plastic-free-bamboo-safety-razor-10-blades",
        "brand": "PureRoot",
        "sku": "ECO-CARE-004",
        "short_description": "Precision double-edge safety razor with sustainable bamboo grip & steel blades.",
        "description": "Designed for a smooth, irritation-free shave that lasts a lifetime. Includes 10 recyclable Swedish stainless steel blades packed in kraft paper.",
        "price": 949.00,
        "discount_price": 799.00,
        "stock_quantity": 33,
        "eco_score": 95,
        "sustainability_info": "Zero disposable plastic cartridges; steel blades are 100% recyclable.",
        "reusable_benefits": "Eliminates dozens of non-recyclable plastic razor heads every year.",
        "plastic_saved_grams": 450,
        "tags": "safety razor, grooming, bamboo, zero-waste, plastic-free",
        "is_featured": False,
        "is_bestseller": False,
        "is_new_arrival": False,
        "sales_count": 48,
        "motif": "razor",
    },
    # 6. Gardening
    {
        "category_slug": "gardening",
        "name": "Heirloom Kitchen Herb & Microgreens Seed Kit (8 Varieties)",
        "slug": "heirloom-kitchen-herb-seed-kit-8",
        "brand": "GrowWild",
        "sku": "ECO-GARD-001",
        "short_description": "Non-GMO basil, mint, coriander, parsley, thyme, oregano, arugula & microgreen seeds.",
        "description": "Everything needed to start a windowsill herb garden: 8 heirloom seed packets, compressed coco-coir discs, wooden plant markers, and an organic growing guide.",
        "price": 599.00,
        "discount_price": 479.00,
        "stock_quantity": 58,
        "eco_score": 98,
        "sustainability_info": "Open-pollinated non-GMO heirloom seeds with peat-free coconut husk growing discs.",
        "reusable_benefits": "Grows fresh culinary herbs at home, eliminating plastic clamshell herb packaging.",
        "plastic_saved_grams": 340,
        "tags": "seed kit, herbs, gardening, heirloom, urban-garden",
        "is_featured": True,
        "is_bestseller": True,
        "is_new_arrival": False,
        "sales_count": 135,
        "motif": "gardening",
    },
    {
        "category_slug": "gardening",
        "name": "Biodegradable Terracotta & Coir Self-Watering Pots (Set of 3)",
        "slug": "biodegradable-terracotta-coir-plant-pots-3",
        "brand": "GrowWild",
        "sku": "ECO-GARD-002",
        "short_description": "Breathable natural clay and coconut-fiber planters ideal for balconies and desks.",
        "description": "Hand-molded porous pots that promote healthy root aeration while regulating soil moisture naturally without plastic nursery tubs.",
        "price": 849.00,
        "discount_price": 699.00,
        "stock_quantity": 29,
        "eco_score": 93,
        "sustainability_info": "Kiln-fired local river clay & upcycled coconut coir liners; zero synthetic resin.",
        "reusable_benefits": "Replaces 3 conventional polypropylene flower pots.",
        "plastic_saved_grams": 540,
        "tags": "plant pots, terracotta, coir, balcony, planters",
        "is_featured": False,
        "is_bestseller": False,
        "is_new_arrival": True,
        "sales_count": 44,
        "motif": "gardening",
    },
    {
        "category_slug": "gardening",
        "name": "Ergonomic Ash-Wood & Recycled Steel Gardening Tool Set",
        "slug": "ash-wood-recycled-steel-gardening-tools",
        "brand": "GrowWild",
        "sku": "ECO-GARD-003",
        "short_description": "3-piece trowel, transplanter & cultivator forged from recycled carbon steel.",
        "description": "Heavy-duty hand tools built for raised beds, terrace gardens, and potting benches. Contoured FSC-certified ash handles reduce wrist fatigue.",
        "price": 1099.00,
        "discount_price": 899.00,
        "stock_quantity": 24,
        "eco_score": 91,
        "sustainability_info": "Forged from 75% recycled steel with sustainably harvested FSC ash-wood handles.",
        "reusable_benefits": "Built for decades of outdoor gardening instead of disposable plastic-handled tools.",
        "plastic_saved_grams": 410,
        "tags": "gardening tools, trowel, steel, wood, terrace garden",
        "is_featured": False,
        "is_bestseller": False,
        "is_new_arrival": False,
        "sales_count": 39,
        "motif": "gardening",
    },
    {
        "category_slug": "gardening",
        "name": "Terracotta Home Kitchen Composter Bin + Bokashi Bran (12L)",
        "slug": "terracotta-home-kitchen-composter-bin-12l",
        "brand": "GrowWild",
        "sku": "ECO-GARD-004",
        "short_description": "Odor-free breathable clay composter to turn kitchen scraps into rich garden compost.",
        "description": "Aesthetic countertop or balcony terracotta composter with natural aeration pores, tight-fitting lid, and 1kg organic microbe-rich starter bran.",
        "price": 1699.00,
        "discount_price": 1399.00,
        "stock_quantity": 9,  # Low stock sample
        "eco_score": 97,
        "sustainability_info": "Handcrafted terracotta clay requiring zero plastic bin liners or electricity.",
        "reusable_benefits": "Diverts household organic waste from landfills and replaces bagged chemical fertilizers.",
        "plastic_saved_grams": 900,
        "tags": "compost, composter, terracotta, zero-waste, organic",
        "is_featured": True,
        "is_bestseller": False,
        "is_new_arrival": True,
        "sales_count": 73,
        "motif": "gardening",
    },
]


def seed_database(static_root: Path | None = None) -> None:
    if static_root is None:
        static_root = Path(__file__).resolve().parent.parent / "static"

    ensure_generated_assets(static_root, PRODUCTS_DATA, CATEGORIES_DATA)

    # 1. Users (admin layelkmanoj + customer lallu + demo reviewer)
    admin = User.query.filter_by(username="layelkmanoj").first()
    if not admin:
        admin = User(
            username="layelkmanoj",
            email="admin@ecocart.in",
            full_name="Manoj Layel (Admin)",
            phone="9876543210",
            role="admin",
            avatar_color="#1B4332",
        )
        admin.set_password("Lemuel@123")
        db.session.add(admin)

    lallu = User.query.filter_by(username="lallu").first()
    if not lallu:
        lallu = User(
            username="lallu",
            email="lallu@ecocart.in",
            full_name="Lallu Kumar",
            phone="9123456780",
            role="customer",
            avatar_color="#2D6A4F",
        )
        lallu.set_password("lallu@123")
        db.session.add(lallu)

    ananya = User.query.filter_by(username="ananya_green").first()
    if not ananya:
        ananya = User(
            username="ananya_green",
            email="ananya@example.com",
            full_name="Ananya Sharma",
            phone="9811223344",
            role="customer",
            avatar_color="#40916C",
        )
        ananya.set_password("Ananya@123")
        db.session.add(ananya)

    db.session.flush()

    # 2. Categories
    cat_map: dict[str, Category] = {}
    for cdata in CATEGORIES_DATA:
        cat = Category.query.filter_by(slug=cdata["slug"]).first()
        if not cat:
            cat = Category(
                name=cdata["name"],
                slug=cdata["slug"],
                description=cdata["description"],
                icon=cdata["icon"],
                image_url=cdata["image_url"],
                display_order=cdata["display_order"],
                is_active=True,
            )
            db.session.add(cat)
            db.session.flush()
        cat_map[cdata["slug"]] = cat

    # 3. Products & Product Images
    prod_map: dict[str, Product] = {}
    for pdata in PRODUCTS_DATA:
        prod = Product.query.filter_by(sku=pdata["sku"]).first()
        if not prod:
            prod = Product(
                category_id=cat_map[pdata["category_slug"]].id,
                name=pdata["name"],
                slug=pdata["slug"],
                brand=pdata["brand"],
                sku=pdata["sku"],
                short_description=pdata["short_description"],
                description=pdata["description"],
                price=pdata["price"],
                discount_price=pdata["discount_price"],
                stock_quantity=pdata["stock_quantity"],
                rating=4.70,
                review_count=0,
                is_available=True,
                eco_score=pdata["eco_score"],
                sustainability_info=pdata["sustainability_info"],
                reusable_benefits=pdata["reusable_benefits"],
                plastic_saved_grams=pdata["plastic_saved_grams"],
                tags=pdata["tags"],
                is_featured=pdata["is_featured"],
                is_bestseller=pdata["is_bestseller"],
                is_new_arrival=pdata["is_new_arrival"],
                sales_count=pdata["sales_count"],
            )
            db.session.add(prod)
            db.session.flush()

            for idx in range(3):
                db.session.add(
                    ProductImage(
                        product_id=prod.id,
                        image_url=f"/static/images/products/{prod.slug}-{idx + 1}.jpg",
                        alt_text=f"{prod.name} - View {idx + 1}",
                        is_primary=(idx == 0),
                        sort_order=idx,
                    )
                )
        prod_map[pdata["sku"]] = prod

    # 4. Coupons
    coupons_seed = [
        ("ECO15", "15% off on orders above ₹799 (max ₹400)", "percent", 15, 799, 400, 500),
        ("GREEN100", "Flat ₹100 off on orders above ₹499", "flat", 100, 499, None, 1000),
        ("EARTHDAY20", "20% off on orders above ₹1499 (max ₹600)", "percent", 20, 1499, 600, 250),
    ]
    for code, desc, dtype, val, min_amt, max_disc, limit in coupons_seed:
        if not Coupon.query.filter_by(code=code).first():
            db.session.add(
                Coupon(
                    code=code,
                    description=desc,
                    discount_type=dtype,
                    discount_value=val,
                    min_order_amount=min_amt,
                    max_discount_amount=max_disc,
                    usage_limit=limit,
                    used_count=5,
                    is_active=True,
                )
            )

    # 5. Banners
    if Banner.query.count() == 0:
        db.session.add_all(
            [
                Banner(
                    title="Live Lightly. Shop Sustainably.",
                    subtitle="Discover 100% plastic-free, ethically sourced essentials crafted to replace single-use waste in your daily life.",
                    badge_text="NEW EARTH COLLECTION",
                    cta_text="Explore Sustainable Shop",
                    cta_link="/shop",
                    image_url="/static/images/banners/hero-main.jpg",
                    position="hero",
                    display_order=1,
                    is_active=True,
                ),
                Banner(
                    title="Track Every Gram of Plastic You Save",
                    subtitle="Every EcoCart product carries a transparent Eco Score (0–100) and real-time impact insights in your personal dashboard.",
                    badge_text="ECO IMPACT TRACKER",
                    cta_text="Open Eco Impact Dashboard",
                    cta_link="/eco-impact",
                    image_url="/static/images/banners/eco-collection.jpg",
                    position="collection",
                    display_order=1,
                    is_active=True,
                ),
            ]
        )

    # 6. Sample Address & Historical Orders for Customer `lallu` & `ananya`
    if Address.query.filter_by(user_id=lallu.id).count() == 0:
        db.session.add(
            Address(
                user_id=lallu.id,
                label="Hostel / Home",
                full_name="Lallu Kumar",
                phone="9123456780",
                address_line1="42 Green Park Avenue, Near University Gate",
                address_line2="Block B, Room 204",
                city="Bengaluru",
                state="Karnataka",
                pin_code="560001",
                is_default=True,
            )
        )

    now = datetime.now(timezone.utc).replace(tzinfo=None)
    if Order.query.count() == 0:
        sample_orders = [
            {
                "order_number": "ECO-20261118-1001",
                "user": lallu,
                "days_ago": 18,
                "status": "Delivered",
                "payment_method": "UPI",
                "payment_status": "Paid",
                "items": [("ECO-ESS-001", 1), ("ECO-ESS-002", 2), ("ECO-CARE-003", 1)],
            },
            {
                "order_number": "ECO-20261126-1002",
                "user": lallu,
                "days_ago": 10,
                "status": "Delivered",
                "payment_method": "Card",
                "payment_status": "Paid",
                "items": [("ECO-STAT-001", 2), ("ECO-GARD-001", 1)],
            },
            {
                "order_number": "ECO-20261201-1003",
                "user": lallu,
                "days_ago": 3,
                "status": "Shipped",
                "payment_method": "Cash on Delivery",
                "payment_status": "Pending",
                "items": [("ECO-HOME-001", 1), ("ECO-ESS-003", 1)],
            },
            {
                "order_number": "ECO-20261202-1004",
                "user": ananya,
                "days_ago": 2,
                "status": "Processing",
                "payment_method": "UPI",
                "payment_status": "Paid",
                "items": [("ECO-FASH-001", 2), ("ECO-CARE-001", 1)],
            },
        ]

        for odata in sample_orders:
            u = odata["user"]
            created = now - timedelta(days=odata["days_ago"])
            subtotal = 0.0
            prod_disc = 0.0
            total_plastic = 0
            weighted_eco = 0
            total_qty = 0

            order_items = []
            for sku, qty in odata["items"]:
                p = prod_map[sku]
                unit = p.effective_price
                orig = float(p.price)
                line = round(unit * qty, 2)
                subtotal += round(orig * qty, 2)
                prod_disc += round((orig - unit) * qty, 2)
                total_plastic += p.plastic_saved_grams * qty
                weighted_eco += p.eco_score * qty
                total_qty += qty
                order_items.append(
                    OrderItem(
                        product_id=p.id,
                        product_name=p.name,
                        product_sku=p.sku,
                        product_image=p.primary_image,
                        unit_price=unit,
                        original_price=orig,
                        quantity=qty,
                        line_total=line,
                        eco_score=p.eco_score,
                        plastic_saved_grams=p.plastic_saved_grams * qty,
                    )
                )

            net_items = round(subtotal - prod_disc, 2)
            shipping = 0.0 if net_items >= 999 else 79.0
            total_amt = round(net_items + shipping, 2)
            avg_eco = int(round(weighted_eco / max(1, total_qty)))

            order = Order(
                order_number=odata["order_number"],
                user_id=u.id,
                customer_name=u.full_name,
                customer_email=u.email,
                customer_phone=u.phone or "9876543210",
                shipping_address="42 Green Park Avenue, Block B",
                city="Bengaluru",
                state="Karnataka",
                pin_code="560001",
                subtotal=subtotal,
                product_discount=prod_disc,
                coupon_discount=0.0,
                shipping_charge=shipping,
                total_amount=total_amt,
                total_plastic_saved_grams=total_plastic,
                avg_eco_score=avg_eco,
                status=odata["status"],
                payment_method=odata["payment_method"],
                payment_status=odata["payment_status"],
                status_updated_at=created,
                created_at=created,
                updated_at=created,
            )
            order.items = order_items
            db.session.add(order)
            db.session.flush()

            db.session.add(
                Payment(
                    order_id=order.id,
                    user_id=u.id,
                    payment_method=odata["payment_method"],
                    transaction_ref=f"TXN-{odata['order_number']}",
                    amount=total_amt,
                    status=odata["payment_status"],
                    payment_details_masked=(
                        "lallu@okaxis"
                        if odata["payment_method"] == "UPI"
                        else ("VISA •••• 4242" if odata["payment_method"] == "Card" else "Pay on Delivery")
                    ),
                    paid_at=created if odata["payment_status"] == "Paid" else None,
                    created_at=created,
                )
            )

    # 7. Sample Product Reviews
    if Review.query.count() == 0:
        sample_reviews = [
            ("ECO-ESS-001", lallu, 5, "Keeps water icy cold all day!", "Been carrying this to college lectures for 3 weeks. Zero leaks and the bamboo grip feels super premium.", True),
            ("ECO-ESS-001", ananya, 5, "Best plastic-free bottle", "Love the copper insulation and sturdy cap. Worth every rupee.", False),
            ("ECO-CARE-003", lallu, 5, "Amazing lather & zero plastic bottle", "I was skeptical about shampoo bars at first, but this rosemary bar lasts forever and leaves hair soft.", True),
            ("ECO-STAT-001", lallu, 5, "Thick recycled pages, no ink bleed", "Perfect for my B.Tech project notes. Even fountain pens don't bleed through.", True),
            ("ECO-FASH-001", ananya, 5, "Super soft organic cotton", "Breathable fabric and rich botanical green color that hasn't faded after 5 washes.", True),
            ("ECO-GARD-001", lallu, 4, "Basil sprouted in 5 days!", "Great beginner kit for my hostel balcony. The coco-coir discs expand nicely.", True),
            ("ECO-HOME-001", ananya, 5, "Sturdy bamboo utensils", "No rough edges, cleans easily, and looks great on the kitchen counter.", False),
        ]
        for sku, reviewer, rating, title, comment, verified in sample_reviews:
            prod = prod_map.get(sku)
            if prod:
                db.session.add(
                    Review(
                        product_id=prod.id,
                        user_id=reviewer.id,
                        rating=rating,
                        title=title,
                        comment=comment,
                        is_verified_purchase=verified,
                        is_approved=True,
                    )
                )
        db.session.flush()

        # Recalculate ratings for reviewed products
        for prod in prod_map.values():
            approved = [r for r in prod.reviews.all() if r.is_approved]
            if approved:
                prod.review_count = len(approved)
                prod.rating = round(sum(r.rating for r in approved) / len(approved), 2)

    # 8. Sample Contact Message for Admin inbox
    if ContactMessage.query.count() == 0:
        db.session.add(
            ContactMessage(
                name="Rohan Verma",
                email="rohan.verma@example.com",
                subject="Bulk order inquiry for college fest eco-kits",
                message="Hi EcoCart team, our university sustainability club would like to order 50 bamboo bottles and cloth totes. Do you offer institutional discounts?",
                status="New",
            )
        )

    db.session.commit()


if __name__ == "__main__":
    from app import create_app

    app = create_app()
    with app.app_context():
        db.create_all()
        seed_database()
        print("EcoCart database seeded successfully!")
