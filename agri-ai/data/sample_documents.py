"""
Sample agricultural knowledge base documents.
These will be embedded and stored in FAISS.
"""

AGRICULTURE_DOCUMENTS = [
    {
        "title": "Rice Farming Guide",
        "category": "crop_guide",
        "source": "agricultural_ministry",
        "content": """
        Rice (Oryza sativa) is one of the most important staple crops in Asia. 
        Key requirements for rice cultivation:
        
        Soil: Rice requires loamy or clay loam soil with pH 6.5-7.0. 
        The field should be prepared by ploughing and puddling.
        
        Water Management: Rice is generally grown in flooded conditions with 
        standing water of 5-10 cm. Water should be drained during harvesting.
        
        Fertilizer Requirements:
        - Nitrogen: 60-120 kg/ha (split application)
        - Phosphorus: 30-40 kg/ha
        - Potassium: 30-40 kg/ha
        - Micronutrients: Zinc deficiency is common
        
        Planting: Rice is planted at spacing of 20 x 15 cm for transplanted rice 
        or broadcast at 5-6 kg/100 m² for direct seeding.
        
        Crop Duration: 120-150 days depending on variety
        
        Common Diseases:
        - Blast (leaf and neck): Use fungicides, resistant varieties
        - Sheath blight: Improve drainage, prophylactic sprays
        - Brown spot: Balanced fertilization
        
        Pests:
        - Stem borers: Use pheromone traps, insecticides
        - Gall midge: Adjust planting time
        - Leaf folders: Bio-pesticides
        
        Harvesting: Harvest when 80-85% of grains turn golden brown.
        Moisture should be 15-20% at harvest.
        """
    },
    {
        "title": "Wheat Cultivation",
        "category": "crop_guide",
        "source": "agricultural_ministry",
        "content": """
        Wheat (Triticum aestivum) is a major cereal crop suited to temperate regions.
        
        Soil Requirements: Well-drained loam to clay loam soil with pH 6.0-7.5
        
        Climate: 
        - Temperature: 15-25°C for optimum growth
        - Rainfall: 50-90 cm annually
        - Rabi season crop (Oct-Apr in India)
        
        Sowing:
        - Time: October-November in North India
        - Seed rate: 100-125 kg/ha for timely sown
        - Spacing: 15-20 cm between rows
        - Depth: 4-5 cm
        
        Nutrient Management:
        - Nitrogen: 120-150 kg/ha (3-4 split applications)
        - Phosphorus: 60-80 kg/ha
        - Potassium: 40-50 kg/ha
        - Sulfur: 20-40 kg/ha
        
        Irrigation:
        - Critical stages: Tillering, earing-flowering, grain filling
        - Total water requirement: 45-65 cm
        - 4-5 irrigations usually given
        
        Major Diseases:
        - Rust (leaf, stripe, stem): Use resistant varieties, fungicides
        - Bunt: Treat seed with fungicides
        - Powdery mildew: Sulfur dusting, fungicides
        
        Pests:
        - Shoot fly: Early sowing, insecticides
        - Army worm: Hand picking, insecticides
        
        Harvesting: When grain moisture is 15-20%, usually March-April
        """
    },
    {
        "title": "Soil Nutrient Management",
        "category": "soil_management",
        "source": "soil_science_institute",
        "content": """
        Soil nutrients are essential for plant growth. Key nutrients include:
        
        MACRONUTRIENTS:
        Nitrogen (N):
        - Essential for vegetative growth, protein synthesis
        - Deficiency: Yellowing of older leaves, stunted growth
        - Excess: Excessive vegetative growth, poor grain quality
        - Sources: Urea (46% N), DAP, compost
        
        Phosphorus (P):
        - Important for root development, energy transfer
        - Deficiency: Purple discoloration, stunted growth
        - Excess: Less common, can lock micronutrients
        - Sources: DAP (18% P), SSP, bone meal
        
        Potassium (K):
        - Regulates water uptake, disease resistance
        - Deficiency: Margin scorch on leaves, weak stems
        - Excess: Can reduce Ca and Mg availability
        - Sources: MOP (60% K), KCl, wood ash
        
        SECONDARY NUTRIENTS:
        Sulfur (S): 20 kg/ha recommended
        Calcium (Ca): Usually adequate in most soils
        Magnesium (Mg): 10-15 kg/ha if deficient
        
        MICRONUTRIENTS (Apply 5-10 kg/ha):
        - Zinc (Zn): Critical in rice, wheat
        - Iron (Fe): Needed for chlorophyll synthesis
        - Manganese (Mn): Enzyme activation
        - Copper (Cu): Protein synthesis
        - Boron (B): Cell division, flowering
        - Molybdenum (Mo): Nitrogen fixation
        
        Soil pH and Nutrient Availability:
        - Acidic soils (pH < 6): Limited P, Mo availability
        - Neutral soils (pH 6.5-7.5): Optimal for most crops
        - Alkaline soils (pH > 7.5): Micronutrient deficiencies likely
        
        Testing and Recommendations:
        - Conduct soil tests every 2-3 years
        - Adjust fertilizer based on soil test results
        - Combine inorganic and organic manure for sustainability
        """
    },
    {
        "title": "Integrated Pest Management",
        "category": "pest_disease",
        "source": "pest_management_center",
        "content": """
        Integrated Pest Management (IPM) is a sustainable approach to manage crop pests.
        
        IPM PRINCIPLES:
        1. Prevention: Use resistant varieties, cultural practices
        2. Monitoring: Regular field scouting
        3. Thresholds: Economic threshold for pesticide application
        4. Multiple tactics: Combine cultural, biological, chemical methods
        
        CULTURAL PRACTICES:
        - Crop rotation (2-3 year cycle)
        - Field sanitation (remove crop residue)
        - Proper spacing for air circulation
        - Timely irrigation and drainage
        - Balanced fertilization (avoid excess N)
        
        BIOLOGICAL CONTROL:
        - Predators: Ladybugs, spiders, parasitic wasps
        - Pathogens: Entomopathogenic fungi, bacteria
        - Pheromone traps for monitoring and mass trapping
        
        CHEMICAL CONTROL (Use as last resort):
        - Neem oil: Broad spectrum, safe for beneficial insects
        - Spinosad: Effective on lepidopteran larvae
        - Chlorpyrifos: Broad spectrum organophosphate
        - Imidacloprid: Systemic for sucking insects
        - Sulfur: For mites and fungal diseases
        
        SAFE PESTICIDE APPLICATION:
        - Maintain 10-15 day pre-harvest interval
        - Use recommended concentration
        - Apply in early morning or late evening
        - Wear protective equipment
        - Store safely away from food and water
        
        DISEASE MANAGEMENT:
        - Use disease-free seed/planting material
        - Resistant varieties where available
        - Fungicides: Carbendazim, Mancozeb, Hexaconazole
        - Bactericides: Copper sulfate for bacterial diseases
        - Proper field hygiene essential
        """
    },
    {
        "title": "Cotton Farming Practices",
        "category": "crop_guide",
        "source": "cotton_research_institute",
        "content": """
        Cotton (Gossypium species) is the most important fiber crop globally.
        
        CLIMATE AND SOIL:
        - Temperature: 21-30°C optimal, frost sensitive
        - Well-drained loam to clay loam soils
        - pH: 6.0-7.5 suitable
        - Rainfall: 60-100 cm for rainfed, less with irrigation
        
        LAND PREPARATION:
        - Deep ploughing essential (20-25 cm)
        - 2-3 summers ploughings for weed control
        - Ridges at 90 cm spacing for rainfed
        - Flat beds for irrigated
        
        SOWING:
        - Season: May-June (South India), June-July (North India)
        - Seed rate: 20-25 kg/ha for hybrids
        - Spacing: 90 x 45-60 cm
        - Seed treatment: Carbendazim + Imidacloprid
        
        NUTRIENT MANAGEMENT:
        - Nitrogen: 120-150 kg/ha
        - Phosphorus: 60 kg/ha
        - Potassium: 40-60 kg/ha
        - Sulfur: 25 kg/ha
        - Zinc: 5 kg/ha if required
        
        WATER MANAGEMENT:
        - Critical stages: Flowering and boll development
        - Requires 60-100 cm water in season
        - Mulching helpful for moisture conservation
        
        MAJOR PESTS:
        - Bollworms: Helicoverpa, Earias - use Bt cotton varieties
        - Jassids: Yellow leaf symptoms - spray imidacloprid
        - Whiteflies: Vector for leaf curl disease - manage with neem oil
        - Pink bollworm: Susceptible resistant varieties
        
        DISEASES:
        - Leaf curl: Insect vector control, resistant varieties
        - Wilt: Use resistant hybrids, crop rotation
        - Bacterial blight: Seed treatment, resistant varieties
        
        HARVEST:
        - 140-160 days from planting
        - Pick when bolls are fully open and fiber white
        - Stagger picking to avoid over-ripeness
        """
    },
    {
        "title": "Organic Farming Methods",
        "category": "sustainable_farming",
        "source": "organic_farming_board",
        "content": """
        Organic farming avoids synthetic pesticides and fertilizers, promoting sustainability.
        
        ORGANIC MANURES:
        1. Compost:
           - Method: Pit method or bin composting
           - Input materials: Crop residue, animal dung, kitchen waste
           - Duration: 3-4 months for maturity
           - Application: 5-10 tons/ha
        
        2. Vermicompost:
           - Earthworm-based decomposition
           - Rich in nutrients and microbes
           - Application: 2-5 tons/ha
        
        3. Green Manure:
           - Legume crops like dhaincha, sesbania
           - Incorporate tissue into soil
           - Adds 30-50 kg N/ha
        
        BIOPESTICIDES:
        1. Neem (Azadirachta indica):
           - Extract: 3-5% neem oil
           - Effective against most insects and fungal diseases
           - Safety: Zero residue
        
        2. Panchagavya:
           - Cow dung, ghee, milk, curds, jaggery
           - Biostimulant and pest repellent
           - Spray every 15 days
        
        3. Trichoderma:
           - Beneficial fungus
           - Controls soil-borne diseases
           - Application: 5 kg/ha per crop
        
        4. Bacillus thuringiensis (Bt):
           - Bacterial pesticide for caterpillars
           - Spray when pest is in larval stage
        
        SOIL BUILDING:
        - Crop rotation (include legumes)
        - Reduce tillage to preserve soil structure
        - Maintain organic matter through mulching
        - Integrate livestock for nutrient cycling
        
        PHYSICAL PEST MANAGEMENT:
        - Hand-picking for larger insects
        - Light traps for nocturnal insects
        - Pheromone traps for mass trapping
        - Sticky traps for flying insects
        
        CHALLENGES AND SOLUTIONS:
        - Lower initial yields: Use cover crops, intercropping
        - Higher labor cost: Mechanize where possible
        - Pest pressure: Use resistant varieties, IPM tactics
        """
    },
    {
        "title": "Irrigation Management",
        "category": "water_management",
        "source": "water_resources_dept",
        "content": """
        Efficient irrigation management is crucial for crop productivity and water conservation.
        
        IRRIGATION METHODS:
        
        1. Surface Irrigation:
           - Furrow irrigation: For row crops like rice, wheat
           - Basin irrigation: For orchards and vineyards
           - Flood irrigation: Field irrigation with standing water
           - Pros: Low cost, simple
           - Cons: 40-60% efficiency, waterlogging risk
        
        2. Sprinkler Irrigation:
           - Suitable for: Most crops in hilly areas
           - Coverage: 70-85% efficiency
           - Cost: Medium
           - Advantage: Even distribution, soil structure protection
        
        3. Drip Irrigation:
           - Suitable for: High-value crops, vegetables, orchards
           - Efficiency: 85-95%
           - Cost: High initial investment
           - Advantage: Water savings, targeted nutrition
        
        CROP-SPECIFIC WATER REQUIREMENTS:
        
        RICE: 100-150 cm annual
        - Vegetative stage: 5 cm standing water
        - Reproductive stage: 7-10 cm
        - Maturity stage: Field dry
        
        WHEAT: 45-65 cm annual
        - CRI stage (crown root initiation): 50 mm
        - Earing-flowering: Critical
        - Grain filling: Important
        
        COTTON: 60-100 cm annual
        - Flowering and boll development: Critical
        - Vegetative stage: Moderate
        
        SUGARCANE: 200-250 cm annual
        - Heavy drinker crop
        - Monthly requirement: 15-25 cm
        
        VEGETABLES:
        - Tomato: 40-50 cm at 10-15 day intervals
        - Potatoes: 40-60 cm, critical at tuber initiation
        - Onion: 30-45 cm, reduce before harvest
        
        SCHEDULING IRRIGATION:
        1. IW/CPE Method (Irrigation Water/Cumulative Pan Evaporation):
           - Apply irrigation when CPE = IW ratio completed
           - Reduces water waste
        
        2. Soil Moisture Depletion Method:
           - Irrigate when 50% of available water depleted
           - Most accurate method
        
        3. Simple Observation:
           - Soil color change (dry = lighter)
           - Plant appearance (wilting signals need)
           - Useful for smallholder farmers
        
        WATER QUALITY ISSUES:
        - Salinity: Leach soils, use salt-tolerant varieties
        - pH: Acidic water unsuitable, treat if needed
        - Heavy metals: Test water source regularly
        """
    },
    {
        "title": "Crop Disease Identification",
        "category": "pest_disease",
        "source": "plant_pathology_lab",
        "content": """
        Early disease identification enables timely management and yield protection.
        
        COMMON RICE DISEASES:
        
        1. BLAST:
           Symptoms: Diamond-shaped necrotic spots on leaves, grayish center
           Conditions: Cool, wet weather, high humidity
           Control: Use resistant varieties, spray Carbendazim 0.1%
        
        2. SHEATH BLIGHT:
           Symptoms: Elliptical lesions on leaf sheath, expanding upward
           Conditions: Dense crop, poor air circulation
           Control: Improve drainage, reduce spacing
        
        3. BROWN SPOT:
           Symptoms: Brown spots with yellowish halo on leaves
           Conditions: Unbalanced nitrogen, high humidity
           Control: Balanced fertilization, improve drainage
        
        WHEAT DISEASES:
        
        1. RUST:
           - Leaf rust: Orange pustules on leaf surface
           - Stem rust: Linear pustules on stem
           - Strip rust: Yellow-orange stripes
           Control: Use resistant varieties, spray Propiconazole
        
        2. POWDERY MILDEW:
           Symptoms: White powder on leaves and stems
           Control: Sulfur dust, spray Tridemorph
        
        3. BUNT (SMUT):
           Symptoms: Grain head replaced with black spore mass
           Control: Treat seed with Carbendazim
        
        COTTON DISEASES:
        
        1. LEAF CURL:
           Symptoms: Curled leaves, yellowing, stunting
           Cause: Whitefly vector (Bemisia tabaci)
           Control: Vector control, resistant varieties
        
        2. WILT:
           Symptoms: One-sided wilting, vascular discoloration
           Cause: Fusarium/Verticillium fungi
           Control: Resistant varieties, solarization
        
        VEGETABLE DISEASES:
        
        1. TOMATO BLIGHT:
           Symptoms: Water-soaked spots on leaves, stem rot
           Control: Mancozeb spray, improve ventilation
        
        2. POTATO LATE BLIGHT:
           Symptoms: Water-soaked spots, white mold on undersurface
           Control: Mancozeb, Chlorothalonil, destroy infected leaves
        
        DISEASE DIAGNOSIS STEPS:
        1. Observe symptoms carefully
        2. Check host-pathogen-environment interaction
        3. Collect samples, take photos
        4. Consult with agricultural extension
        5. Confirm diagnosis before treatment
        
        PREVENTIVE MEASURES:
        - Healthy seed/planting material
        - Crop rotation (2-3 years)
        - Field sanitation
        - Balanced fertilization
        - Timely irrigation
        - Use of resistant varieties wherever possible
        """
    }
]

def get_sample_documents():
    """Get sample agricultural documents for knowledge base."""
    return AGRICULTURE_DOCUMENTS
