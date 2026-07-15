import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="Ingredient Chef - AI Culinary Assistant",
    page_icon="🥑",
    layout="wide"
)

# 2. Injecting the Warm Organic CSS Theme
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# 3. Session State Initialization
if "generate_clicked" not in st.session_state:
    st.session_state.generate_clicked = False

# 4. Top Navigation Bar
nav_col1, nav_col2 = st.columns([2, 1])
with nav_col1:
    st.markdown("<h2 class='main-header'>🥑 INGREDIENT <span style='color:#E07A5F; font-style: italic;'>CHEF</span></h2>", unsafe_allow_html=True)
with nav_col2:
    st.markdown("<p style='text-align:right; color:#7A827C; font-weight:500; padding-top:18px;'>📖 Digital Cookbook &nbsp;&nbsp; | &nbsp;&nbsp; 📊 Macro Hub &nbsp;&nbsp; | &nbsp;&nbsp; ⚙️ Settings</p>", unsafe_allow_html=True)

# 5. Welcoming Hero Banner
st.markdown(
    '<div class="promo-banner">✨ Snap a picture of your fridge or pantry. Let AI design custom macro-balanced recipes.</div>', 
    unsafe_allow_html=True
)

# 6. Main Layout Split (Left Workspace vs Right Output Canvas)
left_panel, right_panel = st.columns([1.1, 1])

with left_panel:
    # --- CARD 1: UPLOADER & CONFIGURATIONS ---
    st.markdown('<div class="ui-card">', unsafe_allow_html=True)
    st.markdown('<h3 class="section-title">📝 1. Scan & Setup</h3>', unsafe_allow_html=True)
    
    upload_tabs = st.tabs(["📸 Camera / Image Scan", "🛠️ Advanced Controls & Filters"])
    
    detected_count = 0
    ingredients_list = []
    
    with upload_tabs[0]:
        uploaded_file = st.file_uploader(
            "Drop your ingredient photo here...", 
            type=["jpg", "jpeg", "png"],
            label_visibility="collapsed"
        )
        
        if uploaded_file is not None:
            st.image(uploaded_file, caption="Target Scan Image", use_container_width=True)
            st.success("✨ Image uploaded successfully!")
            detected_count = 6
            ingredients_list = [
                "Chicken Breast (200g)", "Fresh Spinach", "Garlic Cloves",
                "Roma Tomatoes", "Red Onion", "Lemons"
            ]
        else:
            st.info("ℹ️ Upload an image of your raw food ingredients to automatically extract your list.")
            
    with upload_tabs[1]:
        st.markdown("**Strictness Mode**")
        pantry_mode = st.radio(
            "Pantry Mode Settings",
            ["Strict Mode (Use ONLY identified items)", "Flexible Mode (AI can include staples like oils, spices, water)"],
            label_visibility="collapsed"
        )
        
        st.markdown("<br>**Hardware & Appliance Constraints**", unsafe_allow_html=True)
        appliance = st.multiselect(
            "Limit cooking methods",
            ["Air Fryer Only", "Microwave Safe", "No-Oven/Stovetop", "One-Pot Cooking Only"],
            placeholder="Select constraints if any"
        )

    # --- CARD 2: INTERACTIVE INGREDIENT TWEAKING ---
    if ingredients_list:
        st.markdown('<div class="scanned-box">', unsafe_allow_html=True)
        st.markdown("<h5 style='color: #1E3B2B; margin-bottom:10px;'>☑️ Review & Refine Detected Items</h5>", unsafe_allow_html=True)
        st.caption("Uncheck items the AI misidentified, or add manually below:")
        
        c1, c2 = st.columns(2)
        with c1:
            check1 = st.checkbox(ingredients_list[0], value=True)
            check2 = st.checkbox(ingredients_list[1], value=True)
            check3 = st.checkbox(ingredients_list[2], value=True)
        with c2:
            check4 = st.checkbox(ingredients_list[3], value=True)
            check5 = st.checkbox(ingredients_list[4], value=True)
            check6 = st.checkbox(ingredients_list[5], value=True)
            
        st.text_input("➕ Missed something? Add extra items manually:", placeholder="e.g. Olive oil, Sea Salt")
        st.markdown('</div><br>', unsafe_allow_html=True)
    else:
        st.markdown("<br>", unsafe_allow_html=True)
    
    # Generate Trigger Call to Action Button
    if st.button(f"⚡ GENERATE RECIPES ({detected_count})", key="gen_btn"):
        st.session_state.generate_clicked = True
        st.rerun()
        
    st.markdown('</div>', unsafe_allow_html=True)


with right_panel:
    # Empty Landing State
    if not st.session_state.generate_clicked:
        st.markdown('<div class="ui-card" style="text-align: center; padding: 85px 20px; border: 2px dashed #D6CDC2; background-color: transparent;">', unsafe_allow_html=True)
        st.markdown("<h3 style='font-family: \"Lora\", serif; color: #7A827C;'>🍽️ Ready for Creation</h3>", unsafe_allow_html=True)
        st.markdown("<p style='color: #94A3B8; font-size:14px; max-width:400px; margin: 0 auto;'>Configure your filters or drop an image to the workspace. Your dynamic culinary recipes and automated health analytics will map instantly right here.</p>", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Active Output Dashboard Screen
    else:
        st.markdown('<div class="ui-card">', unsafe_allow_html=True)
        st.markdown("<h4 style='font-family: \"Lora\", serif; color: #1E3B2B; margin:0;'>🔥 AI RECIPE CANDIDATE <span style='font-size:13px; color:#7A827C; float:right; font-weight:normal; font-family:sans-serif;'>Top Pick matching filters</span></h4>", unsafe_allow_html=True)
        st.markdown("<hr style='margin: 12px 0; border: 0; border-top: 1px solid #EFECE6;'>", unsafe_allow_html=True)
        
        # Main Display Image
        st.image("https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?w=600&auto=format&fit=crop", use_container_width=True)
        
        # Component 2: Serving Size Dynamic Recalculator
        st.markdown("##### 👥 Dynamic Recipe Adjuster")
        servings = st.slider("Select serving numbers to scale macros:", min_value=1, max_value=6, value=1, step=1)
        
        # Base Macro calculation targets
        base_cal = 345
        base_prot = 42
        base_carb = 18
        base_fat = 11
        
        # Metadata Tags
        st.markdown(f'''
        <div class="badge-container">
            <span class="badge badge-rating">⭐ 4.9 Rating</span>
            <span class="badge badge-time">⏱️ {32} mins cooking</span>
            <span class="badge badge-difficulty">🟢 Easy Prep</span>
        </div>
        ''', unsafe_allow_html=True)
        
        st.markdown('<div class="recipe-title">Lemon Garlic Chicken with Spinach & Tomatoes</div>', unsafe_allow_html=True)
        st.markdown("<p style='color:#7A827C; font-size:14px; margin: 6px 0 12px 0;'>A clean, rustic high-protein pan-seared dish targeted precisely to the scanned macro availability.</p>", unsafe_allow_html=True)
        
        # Dynamically scaled Nutritional Dashboard Interface
        st.markdown(f'''
        <div class="metrics-grid">
            <div class="metric-item"><div class="metric-label">Total Calories</div><div class="metric-value" style="color:#E07A5F;">{base_cal * servings} kcal</div></div>
            <div class="metric-item"><div class="metric-label">Protein</div><div class="metric-value" style="color:#2C5E43;">{base_prot * servings} g</div></div>
            <div class="metric-item"><div class="metric-label">Carbs</div><div class="metric-value">{base_carb * servings} g</div></div>
            <div class="metric-item"><div class="metric-label">Fats</div><div class="metric-value">{base_fat * servings} g</div></div>
        </div>
        ''', unsafe_allow_html=True)
        
        # Health & Profile Diet Flags
        st.markdown('<div class="diet-tag">🥗 DIET STATUS: High-Protein, Low-Carb, Sugar-Free, Keto-Adaptable</div>', unsafe_allow_html=True)
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # Operational Interactive Actions
        action_col1, action_col2 = st.columns(2)
        with action_col1:
            st.button("📖 Open Guided Step Mode", key="view_btn")
        with action_col2:
            st.button("🧡 Save to Vault", key="save_btn")
            
        st.markdown('</div>', unsafe_allow_html=True)