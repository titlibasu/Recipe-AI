import streamlit as st
import requests

# =========================
# PAGE CONFIGURATION
# =========================
st.set_page_config(
    page_title="Ingredient Chef - AI Culinary Assistant",
    page_icon="🥑",
    layout="wide"
)

# =========================
# LOAD CSS
# =========================
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# =========================
# SESSION STATE
# =========================
if "generate_clicked" not in st.session_state:
    st.session_state.generate_clicked = False

if "recipes" not in st.session_state:
    st.session_state.recipes = ""

if "ingredients" not in st.session_state:
    st.session_state.ingredients = []

# =========================
# TOP NAVIGATION
# =========================
nav_col1, nav_col2 = st.columns([2, 1])

with nav_col1:
    st.markdown(
        "<h2 class='main-header'>🥑 INGREDIENT "
        "<span style='color:#E07A5F; font-style: italic;'>CHEF</span></h2>",
        unsafe_allow_html=True
    )

with nav_col2:
    st.markdown(
        "<p style='text-align:right; color:#7A827C; "
        "font-weight:500; padding-top:18px;'>"
        "📖 Digital Cookbook &nbsp;&nbsp; | &nbsp;&nbsp; "
        "📊 Macro Hub &nbsp;&nbsp; | &nbsp;&nbsp; ⚙️ Settings</p>",
        unsafe_allow_html=True
    )

# =========================
# HERO BANNER
# =========================
st.markdown(
    """
    <div class="promo-banner">
    ✨ Snap a picture of your fridge or pantry.
    Let AI design custom macro-balanced recipes.
    </div>
    """,
    unsafe_allow_html=True
)

# =========================
# MAIN LAYOUT
# =========================
left_panel, right_panel = st.columns([1.1, 1])

# ==================================================
# LEFT PANEL
# ==================================================
with left_panel:

    st.markdown('<div class="ui-card">', unsafe_allow_html=True)
    st.markdown(
        '<h3 class="section-title">📝 1. Scan & Setup</h3>',
        unsafe_allow_html=True
    )

    upload_tabs = st.tabs(
        [
            "📸 Camera / Image Scan",
            "🛠️ Advanced Controls & Filters"
        ]
    )

    detected_count = 0
    ingredients_list = []

    # ==========================
    # IMAGE TAB
    # ==========================
    with upload_tabs[0]:

        uploaded_file = st.file_uploader(
            "Drop your ingredient photo here...",
            type=["jpg", "jpeg", "png"],
            label_visibility="collapsed"
        )

        if uploaded_file is not None:
            st.image(
                uploaded_file,
                caption="Target Scan Image",
                use_container_width=True
            )

            st.success("✨ Image uploaded successfully!")

            # Demo ingredients
            # Replace later with Gemini Vision API
            ingredients_list = [
                "Chicken Breast",
                "Fresh Spinach",
                "Garlic",
                "Tomato",
                "Onion",
                "Lemon"
            ]

            detected_count = len(ingredients_list)

            st.session_state.ingredients = ingredients_list

        else:
            st.info(
                "ℹ️ Upload an image of your raw ingredients."
            )

    # ==========================
    # ADVANCED SETTINGS
    # ==========================
    with upload_tabs[1]:

        st.markdown("**Strictness Mode**")

        pantry_mode = st.radio(
            "Pantry Mode Settings",
            [
                "Strict Mode (Use ONLY identified items)",
                "Flexible Mode (AI can include staples)"
            ],
            label_visibility="collapsed"
        )

        st.markdown(
            "<br><b>Hardware & Appliance Constraints</b>",
            unsafe_allow_html=True
        )

        appliance = st.multiselect(
            "Limit cooking methods",
            [
                "Air Fryer Only",
                "Microwave Safe",
                "No-Oven/Stovetop",
                "One-Pot Cooking Only"
            ],
            placeholder="Select constraints"
        )

    # ==========================
    # INGREDIENT REVIEW
    # ==========================
    if st.session_state.ingredients:

        st.markdown(
            '<div class="scanned-box">',
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <h5 style='color:#1E3B2B; margin-bottom:10px;'>
            ☑️ Review & Refine Detected Items
            </h5>
            """,
            unsafe_allow_html=True
        )

        selected_ingredients = []

        cols = st.columns(2)

        for i, ingredient in enumerate(st.session_state.ingredients):

            with cols[i % 2]:
                checked = st.checkbox(
                    ingredient,
                    value=True,
                    key=f"ingredient_{i}"
                )

                if checked:
                    selected_ingredients.append(ingredient)

        extra = st.text_input(
            "➕ Add extra items manually:",
            placeholder="Olive oil, Salt, Cheese"
        )

        if extra:
            extras = [
                x.strip()
                for x in extra.split(",")
                if x.strip()
            ]
            selected_ingredients.extend(extras)

        st.markdown("</div>", unsafe_allow_html=True)

    else:
        selected_ingredients = []

    st.markdown("<br>", unsafe_allow_html=True)

    # ==========================
    # GENERATE BUTTON
    # ==========================
    if st.button(
        f"⚡ GENERATE RECIPES ({detected_count})",
        key="gen_btn"
    ):

        if len(selected_ingredients) == 0:
            st.warning("Please upload ingredients first.")

        else:
            with st.spinner("🤖 AI is generating recipes..."):

                try:
                    response = requests.post(
                        "http://localhost:5000/api/recipes/generate",
                        json={
                            "ingredients": selected_ingredients,
                            "mode": pantry_mode,
                            "appliance": appliance
                        }
                    )

                    data = response.json()

                    if data["success"]:
                        st.session_state.recipes = data["recipes"]
                        st.session_state.generate_clicked = True
                        st.rerun()

                    else:
                        st.error(data["message"])

                except Exception as e:
                    st.error(f"Backend Error: {e}")

    st.markdown("</div>", unsafe_allow_html=True)

# ==================================================
# RIGHT PANEL
# ==================================================
with right_panel:

    if not st.session_state.generate_clicked:

        st.markdown(
            """
            <div class="ui-card"
            style="text-align:center;
            padding:85px 20px;
            border:2px dashed #D6CDC2;
            background-color:transparent;">
            <h3 style='font-family:Lora, serif;
            color:#7A827C;'>🍽️ Ready for Creation</h3>

            <p style='color:#94A3B8;
            font-size:14px;
            max-width:400px;
            margin:0 auto;'>

            Configure your filters or upload an image.
            Your AI-generated recipes will appear here.

            </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            '<div class="ui-card">',
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <h3 style='color:#1E3B2B;'>
            🍳 AI Generated Recipes
            </h3>
            """,
            unsafe_allow_html=True
        )

        st.markdown("---")

        st.markdown(st.session_state.recipes)

        if st.button("🔄 Generate Again"):
            st.session_state.generate_clicked = False
            st.session_state.recipes = ""
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)