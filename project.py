# -*- coding: utf-8 -*-
import streamlit as st
import streamlit.components.v1 as components
from PIL import Image
import pandas as pd
import folium
from streamlit_folium import st_folium
import requests
import os
import pickle
import numpy as np

API_KEY = "dd5924080e0771b343e2c1c1c39b8351"

# Language mappings (code -> display name)
LANGUAGE_OPTIONS = {
    "en": "English",
    "hi": "हिंदी",
    "te": "తెలుగు"
}

# Complete translations for all UI text
APP_TRANSLATIONS = {
    "en": {
        "title": "🌾 Smart Crop Recommendation System",
        "caption": "User Interface",
        "language_label": "Language / भाषा / భాష",
        "weather_info": "🌤 Weather Information",
        "enter_city": "Enter City Name",
        "temperature": "🌡 Temperature",
        "humidity": "💧 Humidity",
        "condition": "☁ Condition",
        "upload_soil": "📷 Upload Soil Image (Optional)",
        "upload_hint": "Upload soil image",
        "predicted_soil": "🧪 Predicted Soil Type: ---",
        "input_details": "📋 Enter Soil & Environmental Details",
        "nitrogen": "Nitrogen (N)",
        "phosphorus": "Phosphorus (P)",
        "potassium": "Potassium (K)",
        "temp_c": "Temperature (°C)",
        "humidity_percent": "Humidity (%)",
        "ph_value": "pH Value",
        "rainfall_mm": "Rainfall (mm)",
        "select_soil": "Select Soil Type",
        "predict": "🔍 Predict Crop",
        "recommended_crop": "🌾 Recommended Crop",
        "crop_name": "🌱 Crop Name Here",
        "confidence": "📊 Prediction Confidence: -- %",
        "download_csv": "⬇ Download Report (CSV)",
        "footer": "🌱 UI Designed using Streamlit",
        "login_required": "Please login to access the Smart Crop Recommendation System",
        "fetching_data": "🔄 Fetching weather & soil data...",
        "data_fetched": "✅ Data updated successfully!"
    },
    "hi": {
        "title": "🌾 स्मार्ट फसल अनुशंसा प्रणाली",
        "caption": "उपयोगकर्ता इंटरफ़ेस",
        "language_label": "भाषा / Language",
        "weather_info": "🌤 मौसम की जानकारी",
        "enter_city": "शहर का नाम दर्ज करें",
        "temperature": "🌡 तापमान",
        "humidity": "💧 आर्द्रता",
        "condition": "☁ स्थिति",
        "upload_soil": "📷 मिट्टी की छवि अपलोड करें (वैकल्पिक)",
        "upload_hint": "मिट्टी की छवि अपलोड करें",
        "predicted_soil": "🧪 अनुमानित मिट्टी का प्रकार: ---",
        "input_details": "📋 मिट्टी और पर्यावरणीय विवरण दर्ज करें",
        "nitrogen": "नाइट्रोजन (N)",
        "phosphorus": "फास्फोरस (P)",
        "potassium": "पोटेशियम (K)",
        "temp_c": "तापमान (°C)",
        "humidity_percent": "आर्द्रता (%)",
        "ph_value": "pH मान",
        "rainfall_mm": "वर्षा (मिमी)",
        "select_soil": "मिट्टी का प्रकार चुनें",
        "predict": "🔍 फसल का अनुमान लगाएं",
        "recommended_crop": "🌾 अनुशंसित फसल",
        "crop_name": "🌱 फसल का नाम यहाँ",
        "confidence": "📊 भविष्यवाणी विश्वसनीयता: -- %",
        "download_csv": "⬇ रिपोर्ट डाउनलोड करें (CSV)",
        "footer": "🌱 Streamlit का उपयोग करके डिज़ाइन किया गया",
        "login_required": "स्मार्ट फसल अनुशंसा प्रणाली तक पहुंचने के लिए कृपया लॉगिन करें",
        "fetching_data": "🔄 मौसम और मिट्टी का डेटा प्राप्त कर रहे हैं...",
        "data_fetched": "✅ डेटा सफलतापूर्वक अपडेट हो गया!"
    },
    "te": {
        "title": "🌾 స్మార్ట్ పంట సిఫార్సు వ్యవస్థ",
        "caption": "వినియోగదారు ఇంటర్‌ఫేస్",
        "language_label": "భాష",
        "weather_info": "🌤 వాతావరణ సమాచారం",
        "enter_city": "నగరం పేరు నమోదు చేయండి",
        "temperature": "🌡 ఉష్ణోగ్రత",
        "humidity": "💧 తేమ",
        "condition": "☁ పరిస్థితి",
        "upload_soil": "📷 మట్టి చిత్రాన్ని అప్‌లోడ్ చేయండి (ఐచ్చికం)",
        "upload_hint": "మట్టి చిత్రం అప్‌లోడ్ చేయండి",
        "predicted_soil": "🧪 అంచనా మట్టి రకం: ---",
        "input_details": "📋 మట్టి & పర్యావరణ వివరాలు నమోదు చేయండి",
        "nitrogen": "నైట్రోజన్ (N)",
        "phosphorus": "ఫాస్ఫరస్ (P)",
        "potassium": "పోటాషియం (K)",
        "temp_c": "ఉష్ణోగ్రత (°C)",
        "humidity_percent": "తేమ (%)",
        "ph_value": "pH విలువ",
        "rainfall_mm": "వర్షపాతం (మి.మీ)",
        "select_soil": "మట్టి రకం ఎంచుకోండి",
        "predict": "🔍 పంటను అంచనా వేయండి",
        "recommended_crop": "🌾 సిఫార్సు చేసిన పంట",
        "crop_name": "🌱 పంట పేరు ఇక్కడ",
        "confidence": "📊 అంచనా నమ్మక స్థాయి: -- %",
        "download_csv": "⬇ నివేదిక డౌన్‌లోడ్ చేయండి (CSV)",
        "footer": "🌱 Streamlit తో రూపొందించబడింది",
        "login_required": "స్మార్ట్ పంట సిఫార్సు వ్యవస్థను ఉపయోగించడానికి దయచేసి లాగిన్ అవ్వండి",
        "fetching_data": "🔄 వాతావరణం & మట్టి డేటా తీసుకుంటున్నాం...",
        "data_fetched": "✅ డేటా విజయవంతంగా అప్‌డేట్ అయింది!"
    }
}

# Load or train ML model
if not os.path.exists("crop_model.pkl"):
    # Train model if it doesn't exist
    df = pd.read_csv("Crop_recommendation.csv")
    X = df[['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']]
    y = df['label']
   
    from sklearn.ensemble import RandomForestClassifier
    model = RandomForestClassifier()
    model.fit(X, y)
   
    # Save model
    pickle.dump(model, open("crop_model.pkl", "wb"))
else:
    model = pickle.load(open("crop_model.pkl", "rb"))

# Page config
st.set_page_config(
    page_title="Smart Crop Recommendation",
    page_icon="🌾",
    layout="wide"
)

# Custom CSS
css = """
<style>
.stApp {background: linear-gradient(135deg, #fdfdfd 0%, #1bc42c 100%);}
.custom-card {background: rgba(255,255,255,0.95); padding: 25px; border-radius: 18px; box-shadow: 0 10px 30px rgba(0,0,0,0.12); margin-bottom: 25px;}
[data-testid="stSidebar"] {background: linear-gradient(135deg, #fdfdfd 0%, #1bc42c 100%);}
[data-testid="metric-container"] {background: white; padding: 15px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);}
.stButton > button {border-radius: 10px; height: 45px; font-weight: 600;}
.stNumberInput, .stSelectbox, .stTextInput {background: transparent;}
iframe {border-radius: 12px;}
</style>
"""
st.markdown(css, unsafe_allow_html=True)

# Initialize session state for login
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_email" not in st.session_state:
    st.session_state.user_email = ""

# Check query params for login status and language
query_params = st.query_params
if query_params.get("user"):
    st.session_state.logged_in = True
    st.session_state.user_email = query_params.get("user", "")

# Get language from query params or default to English
selected_lang_code = query_params.get("lang", "en")
t = APP_TRANSLATIONS.get(selected_lang_code, APP_TRANSLATIONS["en"])

# Show login form if not logged in
if not st.session_state.get("logged_in", False):
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        login_path = os.path.join(script_dir, "login.html")
        with open(login_path, "r", encoding="utf-8") as f:
            login_html = f.read()
       
        login_html += f"""
        <script>
        var originalLogin = login;
        login = function() {{
            var t = translations[currentLang];
            var email = document.getElementById("loginEmail").value;
            var password = document.getElementById("loginPassword").value;
           
            if (!email || !password) {{
                document.getElementById("message").innerText = t.failRegister;
                document.getElementById("message").className = "message error";
                document.getElementById("message").style.display = "block";
                return;
            }}
           
            var user = JSON.parse(localStorage.getItem(email));
            if(user && user.password === password) {{
                document.getElementById("message").innerText = t.successLogin;
                document.getElementById("message").className = "message success";
                document.getElementById("message").style.display = "block";
                localStorage.setItem("currentUser", email);
                localStorage.setItem("selectedLanguage", currentLang);
                setTimeout(function() {{
                    window.location.href = "?user=" + encodeURIComponent(email) + "&lang=" + encodeURIComponent(currentLang);
                }}, 1500);
            }} else {{
                document.getElementById("message").innerText = t.failLogin;
                document.getElementById("message").className = "message error";
                document.getElementById("message").style.display = "block";
            }}
        }};
        </script>
        """
        components.html(login_html, height=600, scrolling=True)
    except FileNotFoundError:
        st.error("login.html not found. Please make sure the file exists.")
        st.stop()
   
    st.markdown("---")
    st.caption(t["login_required"])
    st.stop()

# Initialize all session state variables
def init_session_state():
    defaults = {
        "temperature": 25.0, "humidity": 70.0, "rainfall": 100.0,
        "weather_condition": "", "nitrogen": 50, "phosphorus": 50,
        "potassium": 50, "ph": 6.5, "soil_type": "Loamy",
        "lat": 20.5937, "lon": 78.9629, "city": "",
        "city_changed": False, "data_fetched": False
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

init_session_state()

# Function to get coordinates from city name
@st.cache_data(ttl=3600)  # Cache for 1 hour
def get_coordinates(city_name):
    """Get lat/lon from city name using OpenWeatherMap Geocoding API"""
    geocoding_url = f"http://api.openweathermap.org/geo/1.0/direct?q={city_name}&limit=1&appid={API_KEY}"
    try:
        response = requests.get(geocoding_url)
        if response.status_code == 200 and response.json():
            data = response.json()[0]
            return data["lat"], data["lon"], data["name"]
        return None, None, None
    except:
        return None, None, None

# Function to update all data based on coordinates
def update_location_data(lat, lon, city_name):
    """Update weather, soil, and all related data"""
    with st.spinner(t["fetching_data"]):
        # Fetch weather
        weather_info = fetch_weather(lat, lon)
        if weather_info:
            st.session_state.temperature = weather_info["temperature"]
            st.session_state.humidity = weather_info["humidity"]
            st.session_state.rainfall = weather_info["rainfall"]
            st.session_state.weather_condition = weather_info["condition"]
        
        # Fetch soil data
        soil_info = fetch_soil_data(lat, lon)
        if soil_info:
            st.session_state.ph = soil_info["ph"]
            st.session_state.nitrogen = soil_info["nitrogen"]
            st.session_state.phosphorus = soil_info["phosphorus"]
            st.session_state.potassium = soil_info["potassium"]
            st.session_state.soil_type = soil_info["soil_type"]
        
        st.session_state.city = city_name
        st.session_state.city_changed = False
        st.session_state.data_fetched = True
        st.success(t["data_fetched"])
        st.rerun()

# Helper functions (weather and soil - same as before)
def fetch_weather(lat, lon):
    weather_url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(weather_url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return {
                "temperature": float(data["main"]["temp"]),
                "humidity": float(data["main"]["humidity"]),
                "rainfall": float(data.get("rain", {}).get("1h", 0)),
                "condition": data["weather"][0]["description"]
            }
        return None
    except:
        return None

def fetch_soil_data(lat, lon):
    soil_url = f"https://rest.isric.org/soilgrids/v2.0/properties/query?lon={lon}&lat={lat}&property=phh2o&property=nitrogen&property=clay&depth=0-5cm"
    try:
        response = requests.get(soil_url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            layers = data["properties"]["layers"]
            result = {"ph": 6.5, "nitrogen": 50, "clay": 30, "soil_type": "Loamy"}
            
            for layer in layers:
                if layer["name"] == "phh2o" and layer["depths"][0]["values"]["mean"]:
                    result["ph"] = layer["depths"][0]["values"]["mean"] / 10
                if layer["name"] == "nitrogen" and layer["depths"][0]["values"]["mean"]:
                    result["nitrogen"] = int(layer["depths"][0]["values"]["mean"] / 10)
                if layer["name"] == "clay" and layer["depths"][0]["values"]["mean"]:
                    clay = layer["depths"][0]["values"]["mean"]
                    result["clay"] = clay
                    if clay > 40:
                        result["soil_type"] = "Clay"
                    elif clay > 25:
                        result["soil_type"] = "Loamy"
                    else:
                        result["soil_type"] = "Sandy"
            
            result["phosphorus"] = int(result["nitrogen"] * 0.8)
            result["potassium"] = int(result["nitrogen"] * 0.9)
            return result
        return None
    except:
        return None

# Sidebar
with st.sidebar:
    st.markdown("### 📊 Dashboard")
    st.markdown(f"**👋 Welcome, {st.session_state.user_email}**")
    
    new_lang = st.selectbox("🌐 Language", options=list(LANGUAGE_OPTIONS.keys()),
                           index=list(LANGUAGE_OPTIONS.keys()).index(selected_lang_code),
                           format_func=lambda x: LANGUAGE_OPTIONS[x])
    if new_lang != selected_lang_code:
        st.query_params["lang"] = new_lang
        st.rerun()
    
    st.divider()
    if st.button("🏠 Dashboard", use_container_width=True):
        st.balloons()
    if st.button("ℹ️ About", use_container_width=True):
        st.info("🌾 Smart Crop Recommendation System with AI/ML, Weather API, Soil Analysis & Multi-language support")
    if st.button("🚪 Logout", use_container_width=True):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.query_params.clear()
        st.rerun()

# Main UI
st.title(t["title"])
st.caption(t["caption"])

# Weather Section with City Search
st.markdown(f"<div class='custom-card'>", unsafe_allow_html=True)
st.markdown(f"<h3>{t['weather_info']}</h3>", unsafe_allow_html=True)

col1, col2 = st.columns([2, 1])
with col1:
    city_input = st.text_input(t["enter_city"], value=st.session_state.city, 
                              key="city_input", help="Enter city name to auto-fetch weather & soil data")
with col2:
    if st.button("🔍 Fetch Data", use_container_width=True):
        if city_input.strip():
            lat, lon, city_name = get_coordinates(city_input.strip())
            if lat and lon:
                st.session_state.lat = lat
                st.session_state.lon = lon
                update_location_data(lat, lon, city_name)
            else:
                st.error(f"❌ City '{city_input}' not found. Please try another city.")

# Display metrics
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(t["temperature"], f"{st.session_state.temperature:.1f} °C")
with col2:
    st.metric(t["humidity"], f"{st.session_state.humidity:.1f} %")
with col3:
    st.metric(t["condition"], st.session_state.weather_condition or "--")

st.markdown("</div>", unsafe_allow_html=True)

# Map Section
st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
m = folium.Map(
    location=[st.session_state.lat, st.session_state.lon],
    zoom_start=10,
    tiles="CartoDB positron"
)
folium.Marker(
    [st.session_state.lat, st.session_state.lon],
    popup=f"{st.session_state.city or 'Location'}",
    tooltip="Click map to update location"
).add_to(m)
map_data = st_folium(m, width=700, height=400, key="map")
st.markdown("</div>", unsafe_allow_html=True)

# Map click handler
if map_data and map_data.get("last_clicked"):
    lat, lon = map_data["last_clicked"]["lat"], map_data["last_clicked"]["lng"]
    st.session_state.lat = lat
    st.session_state.lon = lon
    # Reverse geocoding to get city name
    reverse_url = f"http://api.openweathermap.org/geo/1.0/reverse?lat={lat}&lon={lon}&limit=1&appid={API_KEY}"
    try:
        resp = requests.get(reverse_url, timeout=5)
        if resp.status_code == 200 and resp.json():
            city_name = resp.json()[0]["name"]
            st.session_state.city = city_name
    except:
        pass
    update_location_data(lat, lon, st.session_state.city)
    st.session_state.city_changed = True

# Input Section
st.markdown(f"<div class='custom-card'><h3>{t['input_details']}</h3>", unsafe_allow_html=True)

# NPK inputs
col1, col2, col3 = st.columns(3)
with col1: N = st.number_input(t["nitrogen"], 0.0, 200.0, 
                              value=float(st.session_state.nitrogen), key="N")
with col2: P = st.number_input(t["phosphorus"], 0.0, 200.0, 
                              value=float(st.session_state.phosphorus), key="P")
with col3: K = st.number_input(t["potassium"], 0.0, 200.0, 
                              value=float(st.session_state.potassium), key="K")

# Environmental inputs
col1, col2, col3 = st.columns(3)
with col1: temperature = st.number_input(t["temp_c"], 0.0, 50.0, 
                                       value=float(st.session_state.temperature), key="temp")
with col2: humidity = st.number_input(t["humidity_percent"], 0.0, 100.0, 
                                    value=float(st.session_state.humidity), key="hum")
with col3: ph = st.number_input(t["ph_value"], 3.0, 14.0, 
                               value=float(st.session_state.ph), key="ph")

rainfall = st.number_input(t["rainfall_mm"], 0.0, 500.0, 
                          value=float(st.session_state.rainfall), key="rain")

soil_type = st.selectbox(t["select_soil"], 
                        ["Clay", "Loamy", "Sandy", "Black", "Red", "Laterite"], 
                        index=["Clay", "Loamy", "Sandy", "Black", "Red", "Laterite"].index(st.session_state.soil_type),
                        key="soil")

st.markdown("</div>", unsafe_allow_html=True)

# Prediction Section
st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
col1, col2 = st.columns([1, 3])
with col1:
    if st.button(t["predict"], use_container_width=True, type="primary"):
        # Update session state
# Prepare data for model
        input_data = np.array([[N, P, K, temperature, humidity, ph, rainfall]])
        
        # Predict
        prediction = model.predict(input_data)[0]
        confidence = np.max(model.predict_proba(input_data)) * 100
        
        st.session_state.predicted_crop = prediction
        st.session_state.confidence = confidence
        
with col2:
    if "predicted_crop" in st.session_state:
        st.success(f"🌱 **{st.session_state.predicted_crop}**")
        st.info(f"📊 Confidence: **{st.session_state.confidence:.1f}%**")
        
        # Results table
        result_df = pd.DataFrame({
            "Parameter": [t["nitrogen"], t["phosphorus"], t["potassium"], 
                        t["temp_c"], t["humidity_percent"], t["ph_value"], 
                        t["rainfall_mm"], t["select_soil"]],
            "Value": [N, P, K, temperature, humidity, ph, rainfall, soil_type]
        })
        st.dataframe(result_df, use_container_width=True)
        
        st.download_button(
            label=t["download_csv"],
            data=result_df.to_csv(index=False).encode('utf-8'),
            file_name=f"{st.session_state.predicted_crop}_recommendation.csv",
            mime="text/csv",
            use_container_width=True
        )

st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown("<div class='custom-card' style='text-align: center;'>", unsafe_allow_html=True)
st.caption(t["footer"])
st.markdown("</div>", unsafe_allow_html=True)