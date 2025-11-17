import streamlit as st
import streamlit.components.v1 as components
import speech_recognition as sr

st.set_page_config(page_title="Nepal Travel Assistant", layout="wide")

# --- Sidebar: Popular Destinations ---
st.sidebar.header("🌄 Popular Destinations in Nepal")
popular_destinations = [
    "Kathmandu",
    "Pokhara",
    "Chitwan National Park",
    "Lumbini",
    "Bhaktapur",
    "Patan",
    "Everest Base Camp",
    "Rara Lake",
    "Bandipur",
    "Janakpur"
]
for place in popular_destinations:
    st.sidebar.write(f"- {place}")

st.sidebar.header("🗺️ Get Directions")
origin = st.sidebar.text_input("Origin (e.g. Kathmandu)")
destination = st.sidebar.text_input("Destination (e.g. Pokhara)")
if st.sidebar.button("Show Directions"):
    if origin and destination:
        maps_url = f"https://www.google.com/maps/dir/{origin}/{destination}"
        st.sidebar.markdown(f"[Open directions in Google Maps]({maps_url})")
        map_embed_url = f"https://www.google.com/maps?q={destination}&output=embed"
        components.html(
            f'<iframe src="{map_embed_url}" width="100%" height="200"></iframe>',
            height=220
        )
    else:
        st.sidebar.warning("Please enter both origin and destination.")

# --- Title and Weather Widget ---
# Create columns for title and weather
title_col1, title_col2 = st.columns([3, 1])

with title_col1:
    st.markdown(
        """
        <div style='text-align: center; margin-bottom: 30px;'>
            <h1>Nepal Travel Assistant</h1>
        </div>
        """,
        unsafe_allow_html=True
    )

with title_col2:
    # Weather Widget - Always visible in top right
    st.markdown(
        """
        <div style='border: 2px solid #4CAF50; padding: 15px; border-radius: 10px; margin-top: 10px; background-color: #f8f9fa;'>
        """,
        unsafe_allow_html=True
    )
    st.markdown("**🌤️ Today's Weather**")
    
    # Quick weather selector
    weather_city = st.selectbox(
        "City:",
        ["Kathmandu", "Pokhara", "Chitwan", "Bhaktapur"],
        key="quick_weather",
        index=0
    )
    
    # Sample weather data
    weather_data = {
        "Kathmandu": {"temp": "22°C", "condition": "☁️ Cloudy", "humidity": "65%"},
        "Pokhara": {"temp": "25°C", "condition": "☀️ Sunny", "humidity": "58%"},
        "Chitwan": {"temp": "28°C", "condition": "🌤️ Partly Cloudy", "humidity": "70%"},
        "Bhaktapur": {"temp": "21°C", "condition": "🌫️ Misty", "humidity": "72%"}
    }
    
    weather = weather_data[weather_city]
    st.write(f"**{weather['temp']}**")
    st.write(weather['condition'])
    st.write(f"Humidity: {weather['humidity']}")
    st.markdown("</div>", unsafe_allow_html=True)

# --- Layout: Directions, Translation, Accommodations ---
col1, col2, col3 = st.columns([1,1,1])

with col1:
    st.markdown(
        """
        <div style='border:2px solid #222; padding:20px; border-radius:10px;'>
        """,
        unsafe_allow_html=True
    )
    st.subheader("🚌 Directions & Bus Fare")
    st.write("Enter your route to get directions and estimated bus fare.")
    bus_origin = st.text_input("Bus Origin", key="bus_origin")
    bus_destination = st.text_input("Bus Destination", key="bus_destination")
    if st.button("Show Bus Directions & Fare"):
        if bus_origin and bus_destination:
            st.markdown(f"[Google Maps Directions](https://www.google.com/maps/dir/{bus_origin}/{bus_destination})")
            
            # Calculate bus fare based on common routes
            route_key = f"{bus_origin.lower()}-{bus_destination.lower()}"
            reverse_route_key = f"{bus_destination.lower()}-{bus_origin.lower()}"
            
            # Bus fare database for common routes
            bus_fares = {
                "kathmandu-pokhara": {"fare": "NPR 800-1200", "duration": "6-7 hours", "type": "Tourist/Local bus"},
                "kathmandu-chitwan": {"fare": "NPR 600-900", "duration": "4-5 hours", "type": "Tourist/Local bus"},
                "kathmandu-bhaktapur": {"fare": "NPR 30-50", "duration": "1 hour", "type": "Local bus"},
                "kathmandu-patan": {"fare": "NPR 25-40", "duration": "45 mins", "type": "Local bus"},
                "kathmandu-nagarkot": {"fare": "NPR 100-150", "duration": "2 hours", "type": "Local bus"},
                "pokhara-chitwan": {"fare": "NPR 500-800", "duration": "4-5 hours", "type": "Tourist/Local bus"},
                "pokhara-lumbini": {"fare": "NPR 400-600", "duration": "4-5 hours", "type": "Local bus"},
                "kathmandu-lumbini": {"fare": "NPR 700-1000", "duration": "7-8 hours", "type": "Tourist/Local bus"},
                "kathmandu-bandipur": {"fare": "NPR 400-600", "duration": "4-5 hours", "type": "Local bus"},
                "pokhara-bandipur": {"fare": "NPR 200-300", "duration": "2-3 hours", "type": "Local bus"}
            }
            
            # Check for exact route or reverse route
            if route_key in bus_fares:
                fare_info = bus_fares[route_key]
                st.success(f"**Bus Fare:** {fare_info['fare']}")
                st.info(f"**Duration:** {fare_info['duration']} | **Bus Type:** {fare_info['type']}")
            elif reverse_route_key in bus_fares:
                fare_info = bus_fares[reverse_route_key]
                st.success(f"**Bus Fare:** {fare_info['fare']}")
                st.info(f"**Duration:** {fare_info['duration']} | **Bus Type:** {fare_info['type']}")
            else:
                # Generic calculation for unknown routes
                st.warning(f"Specific fare data not available for {bus_origin} to {bus_destination}")
                st.info(
                    """
                    **General Bus Fare Guidelines:**
                    • Local routes: NPR 15-30 per km
                    • Highway routes: NPR 20-25 per km  
                    • Tourist buses: 2-3x more expensive
                    • Contact local bus station for exact fares
                    """
                )
        else:
            st.warning("Please enter both bus origin and destination.")
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown(
        """
        <div style='border:2px solid #222; padding:20px; border-radius:10px;'>
        """,
        unsafe_allow_html=True
    )
    st.subheader("🗣️ Translation")
    st.write("Press the button and speak for up to 10 seconds. Your English speech will be translated to Nepali.")

    class FinalNepaliTranslator:
        def __init__(self):
            self.recognizer = sr.Recognizer()
            self.microphone = sr.Microphone()
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)

        def translate_to_nepali(self, text):
            if not text or not text.strip():
                return ""
            return self._comprehensive_translate(text)

        def _comprehensive_translate(self, text):
            phrases = {
                'hello how are you': 'नमस्ते तपाईंलाई कस्तो छ',
                'how are you': 'तपाईंलाई कस्तो छ',
                'i am fine': 'म ठिक छु',
                'i am good': 'म राम्रो छु',
                'hello': 'नमस्ते',
                'hi': 'नमस्ते',
                'where is the bus stop': 'बस स्टप कहाँ छ?',
                'how do i get to the hospital': 'म अस्पताल कसरी जान सक्छु?',
                'how do i get to the market': 'म बजार कसरी जान सक्छु?',
                'how do i get to the school': 'म विद्यालय कसरी जान सक्छु?',
                'how do i get to the airport': 'म विमानस्थल कसरी जान सक्छु?',
                'where is the nearest restaurant': 'सबैभन्दा नजिकको रेस्टुरेन्ट कहाँ छ?',
                'where is the police station': 'प्रहरी कार्यालय कहाँ छ?',
                'can you show me the way': 'के तपाईं मलाई बाटो देखाउन सक्नुहुन्छ?',
                'which way to the temple': 'मन्दिर जाने बाटो कुन हो?',
                'how far is the hospital': 'अस्पताल कति टाढा छ?',
                'is it far from here': 'के यो यहाँबाट टाढा छ?',
                'turn left': 'बायाँ मोड्नुहोस्',
                'turn right': 'दायाँ मोड्नुहोस्',
                'go straight': 'सिधा जानुहोस्',
                'stop here': 'यहाँ रोक्नुहोस्',
                'go back': 'फर्कनुहोस्',
                'cross the road': 'सडक पार गर्नुहोस्',
                'walk ahead': 'अगाडि जानुहोस्',
                'take the first left': 'पहिलो बायाँ मोड्नुहोस्',
                'take the first right': 'पहिलो दायाँ मोड्नुहोस्',
                'follow this road': 'यो सडक पछ्याउनुहोस्',
                'at the corner': 'कुना मा',
                'at the junction': 'जंक्शनमा',
                'near the park': 'पार्क नजिक',
                'next to the bank': 'बैंकको छेउमा',
                
                # Transportation (Bus/Airport)
                'where is the bus station': 'बस स्टेशन कहाँ छ?',
                'what time does the bus leave': 'बस कति बजे छोड्छ?',
                'how much is the bus ticket': 'बस टिकट कति हो?',
                'when is the next bus': 'अर्को बस कहिले छ?',
                'how long is the bus ride': 'बस यात्रा कति लामो छ?',
                'where can i buy a bus ticket': 'म बस टिकट कहाँ किन्न सक्छु?',
                'is this the right bus for': 'के यो सही बस हो',
                'please stop at the next stop': 'कृपया अर्को स्टपमा रोक्नुहोस्',
                'how do i get to the airport': 'म एयरपोर्ट कसरी जान सक्छु?',
                'where is the airport bus': 'एयरपोर्ट बस कहाँ छ?',
                'how much is a taxi to the airport': 'एयरपोर्ट जाने ट्याक्सी कति हो?',
                'can you call a taxi for me': 'के तपाईं मेरो लागि ट्याक्सी बोलाउन सक्नुहुन्छ?',
                'where is the taxi stand': 'ट्याक्सी स्ट्यान्ड कहाँ छ?',
                'is there a direct bus': 'के त्यहाँ सिधा बस छ?',
                'do i need to change buses': 'के मैले बस फेर्नु पर्छ?',
                'what is the bus schedule': 'बस तालिका के हो?',
                'is the bus on time': 'के बस समयमा छ?',
                'where does this bus go': 'यो बस कहाँ जान्छ?',
                'can you help me with my luggage': 'के तपाईं मेरो सामानमा मद्दत गर्न सक्नुहुन्छ?',
                
                # Accommodations
                'where is a good hotel': 'राम्रो होटल कहाँ छ?',
                'how much is a room per night': 'एक रात कोठा कति हो?',
                'do you have any rooms available': 'के तपाईंसँग खाली कोठा छ?',
                'i need a single room': 'मलाई एकल कोठा चाहिन्छ',
                'i need a double room': 'मलाई डबल कोठा चाहिन्छ',
                'what time is check in': 'चेक इन कति बजे हो?',
                'what time is check out': 'चेक आउट कति बजे हो?',
                'does the room have wifi': 'के कोठामा वाइफाइ छ?',
                'does the room have hot water': 'के कोठामा तातो पानी छ?',
                'is breakfast included': 'के बिहानको खाना समावेश छ?',
                'where is the reception': 'रिसेप्शन कहाँ छ?',
                'can i see the room first': 'के म पहिले कोठा हेर्न सक्छु?',
                'is there air conditioning': 'के त्यहाँ एयर कन्डिसनिङ छ?',
                'where is the bathroom': 'बाथरूम कहाँ छ?',
                'do you accept credit cards': 'के तपाईं क्रेडिट कार्ड लिनुहुन्छ?',
                'can i pay by cash': 'के म नगदमा तिर्न सक्छु?',
                'is there a restaurant in the hotel': 'के होटलमा रेस्टुरेन्ट छ?',
                'where can i park my car': 'म मेरो कार कहाँ पार्क गर्न सक्छु?',
                'is parking free': 'के पार्किङ निःशुल्क छ?',
                'do you have room service': 'के तपाईंसँग रूम सर्विस छ?',
                'can you recommend a nearby hotel': 'के तपाईं नजिकको होटल सिफारिश गर्न सक्नुहुन्छ?',
                'is there a guest house nearby': 'के नजिकमा गेस्ट हाउस छ?',
                
                # Tourist Attractions
                'where is the temple': 'मन्दिर कहाँ छ?',
                'what time does the temple open': 'मन्दिर कति बजे खुल्छ?',
                'what time does the temple close': 'मन्दिर कति बजे बन्द हुन्छ?',
                'how much is the entry fee': 'प्रवेश शुल्क कति हो?',
                'is there an entry fee': 'के प्रवेश शुल्क छ?',
                'where is the museum': 'सङ्ग्रहालय कहाँ छ?',
                'are photos allowed': 'के फोटो खिच्न मिल्छ?',
                'is there a tour guide': 'के त्यहाँ टुर गाइड छ?',
                'how much for a guide': 'गाइड कति हो?',
                'where can i buy tickets': 'म टिकट कहाँ किन्न सक्छु?',
                'what are the famous places here': 'यहाँ प्रसिद्ध ठाउँहरू के हुन्?',
                'how do i get to durbar square': 'म दरबार स्क्वेयर कसरी जान सक्छु?',
                'where is pashupatinath temple': 'पशुपतिनाथ मन्दिर कहाँ छ?',
                'where is swayambhunath': 'स्वयंभूनाथ कहाँ छ?',
                'how do i get to boudhanath': 'म बौद्धनाथ कसरी जान सक्छु?',
                'what is the best time to visit': 'जाने राम्रो समय कहिले हो?',
                'is it open today': 'के यो आज खुला छ?',
                'where can i get a map': 'म नक्सा कहाँ पाउन सक्छु?',
                'how long does the tour take': 'टुर कति समय लाग्छ?',
                'are there any festivals today': 'के आज कुनै चाडहरू छन्?',
                'where is the best view': 'सबैभन्दा राम्रो दृश्य कहाँ छ?',
                
                # Common house/location phrases
                'where is your house': 'तपाईंको घर कहाँ छ?',
                'where do you live': 'तपाईं कहाँ बस्नुहुन्छ?',
                'this is my house': 'यो मेरो घर हो',
                'how do i get to your house': 'तपाईंको घरमा कसरी जाने?',
                'where is the toilet': 'शौचालय कहाँ छ?',
                'where is the kitchen': 'भान्साकोठा कहाँ छ?',
                'where is the bedroom': 'शयनकक्ष कहाँ छ?',
                'how much is the rent': 'भाडा कति हो?',
                'where is the water': 'पानी कहाँ छ?',
                'where is the food': 'खाना कहाँ छ?',
                'i need water': 'मलाई पानी चाहिन्छ',
                'i need food': 'मलाई खाना चाहिन्छ',
                'i am hungry': 'मलाई भोक लाग्यो',
                'i am thirsty': 'मलाई तिर्खा लाग्यो',
                'where can i sleep': 'म कहाँ सुत्न सक्छु?',
                'do you have room': 'तपाईंसँग कोठा छ?',
            }
            words = {
                'hello': 'नमस्ते', 'hi': 'नमस्ते', 'bye': 'अलविदा', 'goodbye': 'अलविदा',
                'i': 'म', 'am': 'छु', 'fine': 'ठिक', 'thank': 'धन्यवाद', 'you': 'तपाईं',
                'my': 'मेरो', 'name': 'नाम', 'is': 'छ', 'good': 'राम्रो', 'morning': 'बिहान',
                'where': 'कहाँ', 'bus': 'बस', 'stop': 'रोक्नुहोस्', 'hospital': 'अस्पताल',
                'market': 'बजार', 'school': 'विद्यालय', 'airport': 'विमानस्थल',
                'restaurant': 'रेस्टुरेन्ट', 'police': 'प्रहरी', 'station': 'कार्यालय',
                'show': 'देखाउनुहोस्', 'way': 'बाटो', 'which': 'कुन', 'temple': 'मन्दिर',
                'far': 'टाढा', 'from': 'बाट', 'here': 'यहाँ', 'turn': 'मोड्नुहोस्',
                'left': 'बायाँ', 'right': 'दायाँ', 'go': 'जानुहोस्', 'straight': 'सिधा',
                'stop': 'रोक्नुहोस्', 'back': 'फर्कनुहोस्', 'cross': 'पार गर्नुहोस्',
                'walk': 'हिँड्नुहोस्', 'ahead': 'अगाडि', 'take': 'लिनुहोस्',
                'first': 'पहिलो', 'follow': 'पछ्याउनुहोस्', 'road': 'सडक',
                'corner': 'कुना', 'junction': 'जंक्शन', 'near': 'नजिक', 'park': 'पार्क',
                'next': 'छेउमा', 'bank': 'बैंक',
                # House and common location words
                'house': 'घर', 'home': 'घर', 'room': 'कोठा', 'toilet': 'शौचालय', 'bathroom': 'बाथरूम',
                'kitchen': 'भान्साकोठा', 'bedroom': 'शयनकक्ष', 'water': 'पानी', 'food': 'खाना',
                'your': 'तपाईंको', 'live': 'बस्नुहुन्छ', 'sleep': 'सुत्नुहोस्',
                'need': 'चाहिन्छ', 'hungry': 'भोक', 'thirsty': 'तिर्खा', 'tired': 'थकित',
                'money': 'पैसा', 'price': 'मूल्य', 'cost': 'खर्च', 'cheap': 'सस्तो', 'expensive': 'महँगो',
                'help': 'मद्दत', 'please': 'कृपया', 'sorry': 'माफ गर्नुहोस्',
                'yes': 'हो', 'no': 'होइन', 'maybe': 'सायद', 'ok': 'ठिक छ',
            }
            text_lower = text.lower().strip()
            for phrase in sorted(phrases, key=len, reverse=True):
                if phrase in text_lower:
                    return phrases[phrase]
            result = []
            for word in text_lower.split():
                result.append(words.get(word, word))
            return ' '.join(result)

    translator = FinalNepaliTranslator()

    if "translation" not in st.session_state:
        st.session_state.translation = ""
    if "english_text" not in st.session_state:
        st.session_state.english_text = ""

    if st.button("🎤 Start Recording", key="record"):
        with st.spinner("Listening for 10 seconds..."):
            try:
                with translator.microphone as source:
                    audio = translator.recognizer.listen(source, timeout=10, phrase_time_limit=10)
                st.success("Speech recorded! Translating...")
                english_text = translator.recognizer.recognize_google(audio)
                nepali_text = translator.translate_to_nepali(english_text)
                st.session_state.english_text = english_text
                st.session_state.translation = nepali_text
            except sr.UnknownValueError:
                st.error("Could not understand speech. Please try again.")
            except sr.RequestError:
                st.error("Could not request results; check your internet connection.")
            except Exception as e:
                st.error(f"Error: {e}")

    if st.session_state.english_text:
        st.write("#### 🇺🇸 English:")
        st.info(st.session_state.english_text)
    if st.session_state.translation:
        st.write("#### 🇳🇵 Nepali:")
        st.success(st.session_state.translation)

    st.write("---")
    st.write("You can also type English text below to translate:")

    typed_text = st.text_input("Type English sentence here:", key="typed_text")
    if typed_text:
        nepali_text = translator.translate_to_nepali(typed_text)
        st.write("#### 🇳🇵 Nepali:")
        st.success(nepali_text)
    st.markdown("</div>", unsafe_allow_html=True)

with col3:
    st.markdown(
        """
        <div style='border:2px solid #222; padding:20px; border-radius:10px;'>
        """,
        unsafe_allow_html=True
    )
    st.subheader("🏨 Accommodations")
    st.write("Find hotels and places to stay in popular destinations.")
    selected_place = st.selectbox("Choose a destination", popular_destinations, key="accommodation_place")
    if st.button("Show Accommodations"):
        maps_url = f"https://www.google.com/maps/search/hotels+in+{selected_place}"
        st.markdown(f"[View hotels in {selected_place}]({maps_url})")
        map_embed_url = f"https://www.google.com/maps?q=hotels+in+{selected_place}&output=embed"
        components.html(
            f'<iframe src="{map_embed_url}" width="100%" height="200"></iframe>',
            height=220
        )
    st.markdown("</div>", unsafe_allow_html=True)

# --- New Functional Sections ---
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; margin: 30px 0;'>
        <h2>🌟 Additional Travel Services</h2>
    </div>
    """,
    unsafe_allow_html=True
)

# Create tabs for different functions
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["🚌 Transportation", "🏛️ Attractions", "🍜 Local Food", "📋 Rules & Customs", "💱 Currency Exchange", "🌤️ Weather"])

with tab1:
    st.subheader("🚌 Transportation Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Bus Routes & Schedules**")
        route_from = st.text_input("From:", key="bus_from")
        route_to = st.text_input("To:", key="bus_to")
        
        if st.button("Get Bus Info", key="bus_info"):
            if route_from and route_to:
                st.info(f"**Route:** {route_from} → {route_to}")
                # Sample bus information
                bus_info = {
                    "Kathmandu-Pokhara": {"duration": "6-7 hours", "fare": "NPR 800-1200", "frequency": "Every 30 minutes"},
                    "Kathmandu-Chitwan": {"duration": "4-5 hours", "fare": "NPR 600-900", "frequency": "Every hour"},
                    "Pokhara-Chitwan": {"duration": "4-5 hours", "fare": "NPR 500-800", "frequency": "Every 2 hours"}
                }
                
                route_key = f"{route_from}-{route_to}"
                if route_key in bus_info:
                    info = bus_info[route_key]
                    st.success(f"⏱️ Duration: {info['duration']}")
                    st.success(f"💰 Fare: {info['fare']}")
                    st.success(f"🕐 Frequency: {info['frequency']}")
                else:
                    st.warning("Route information not available. Contact local bus station.")
                    st.info("💰 Average fare: NPR 15-25 per km\n⏱️ Average speed: 40-50 km/h on highways")
    
    with col2:
        st.write("**Airport Transportation**")
        airport_destination = st.selectbox(
            "Select destination from Tribhuvan International Airport:",
            ["Kathmandu City Center", "Thamel", "Bhaktapur", "Patan", "Nagarkot"],
            key="airport_dest"
        )
        
        if st.button("Get Airport Transport Info", key="airport_info"):
            airport_info = {
                "Kathmandu City Center": {"taxi": "NPR 800-1200", "bus": "NPR 25-50", "time": "30-60 mins"},
                "Thamel": {"taxi": "NPR 600-1000", "bus": "NPR 25-50", "time": "45-75 mins"},
                "Bhaktapur": {"taxi": "NPR 1200-1800", "bus": "NPR 50-80", "time": "60-90 mins"},
                "Patan": {"taxi": "NPR 800-1300", "bus": "NPR 30-60", "time": "45-75 mins"},
                "Nagarkot": {"taxi": "NPR 2000-3000", "bus": "NPR 100-150", "time": "90-120 mins"}
            }
            
            info = airport_info[airport_destination]
            st.success(f"🚕 Taxi: {info['taxi']}")
            st.success(f"🚌 Bus: {info['bus']}")
            st.success(f"⏱️ Travel time: {info['time']}")
    
    st.write("---")
    st.write("**Quick Tips:**")
    st.info(
        """
        • Prepaid taxis available at airport
        • Negotiate taxi fares before starting
        • Tourist buses are more comfortable but pricier
        • Local buses are cheapest but can be crowded
        • Book advance tickets for long routes during peak season
        """
    )

with tab2:
    st.subheader("🏛️ Tourist Attractions")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Popular Attractions**")
        attraction_category = st.selectbox(
            "Choose category:",
            ["UNESCO World Heritage Sites", "Temples & Religious Sites", "Museums", "Natural Attractions", "Adventure Activities"],
            key="attraction_cat"
        )
        
        attractions_data = {
            "UNESCO World Heritage Sites": {
                "Kathmandu Durbar Square": {"fee": "NPR 1000 (foreigners)", "time": "6 AM - 7 PM", "duration": "2-3 hours"},
                "Patan Durbar Square": {"fee": "NPR 1000 (foreigners)", "time": "6 AM - 6 PM", "duration": "2-3 hours"},
                "Bhaktapur Durbar Square": {"fee": "NPR 1500 (foreigners)", "time": "6 AM - 6 PM", "duration": "3-4 hours"},
                "Pashupatinath Temple": {"fee": "NPR 1000 (foreigners)", "time": "4 AM - 12 PM, 5 PM - 9 PM", "duration": "2-3 hours"},
                "Boudhanath Stupa": {"fee": "NPR 400 (foreigners)", "time": "24 hours", "duration": "1-2 hours"},
                "Swayambhunath (Monkey Temple)": {"fee": "NPR 200 (foreigners)", "time": "24 hours", "duration": "1-2 hours"},
                "Changu Narayan": {"fee": "NPR 300 (foreigners)", "time": "6 AM - 6 PM", "duration": "1-2 hours"}
            },
            "Temples & Religious Sites": {
                "Manakamana Temple": {"fee": "Free (cable car: NPR 1000 return)", "time": "6 AM - 6 PM", "duration": "Half day"},
                "Muktinath Temple": {"fee": "Free", "time": "4 AM - 12 PM, 1 PM - 10 PM", "duration": "2-3 hours"},
                "Dakshinkali Temple": {"fee": "Free", "time": "6 AM - 5 PM", "duration": "2 hours"},
                "Gorkha Durbar": {"fee": "NPR 30 (Nepali), NPR 300 (foreigners)", "time": "6 AM - 6 PM", "duration": "2-3 hours"}
            },
            "Museums": {
                "National Museum": {"fee": "NPR 30 (Nepali), NPR 300 (foreigners)", "time": "10 AM - 4 PM (closed Tuesdays)", "duration": "2 hours"},
                "Patan Museum": {"fee": "NPR 50 (Nepali), NPR 500 (foreigners)", "time": "10:30 AM - 5:30 PM (closed Tuesdays)", "duration": "2 hours"},
                "Natural History Museum": {"fee": "NPR 25 (Nepali), NPR 250 (foreigners)", "time": "10 AM - 4 PM (closed Saturdays)", "duration": "1.5 hours"}
            },
            "Natural Attractions": {
                "Phewa Lake (Pokhara)": {"fee": "Free (boating: NPR 500/hour)", "time": "24 hours", "duration": "2-3 hours"},
                "Sarangkot": {"fee": "Free", "time": "Best at sunrise/sunset", "duration": "Half day"},
                "Nagarkot": {"fee": "Free", "time": "Best at sunrise/sunset", "duration": "Overnight recommended"},
                "Chitwan National Park": {"fee": "NPR 2000 (foreigners)", "time": "6 AM - 6 PM", "duration": "2-3 days"}
            },
            "Adventure Activities": {
                "Everest Base Camp Trek": {"fee": "Permits: NPR 10,000+", "time": "Best: Oct-Nov, Mar-May", "duration": "12-16 days"},
                "Annapurna Circuit": {"fee": "Permits: NPR 3000+", "time": "Best: Oct-Nov, Mar-May", "duration": "15-20 days"},
                "White Water Rafting": {"fee": "NPR 2000-5000/day", "time": "Sep-Dec, Mar-May", "duration": "1-3 days"},
                "Paragliding (Pokhara)": {"fee": "NPR 8000-12000", "time": "9 AM - 5 PM", "duration": "30 minutes"}
            }
        }
        
        if attraction_category in attractions_data:
            st.write(f"**{attraction_category}:**")
            for name, info in attractions_data[attraction_category].items():
                st.write(f"**{name}**")
                st.write(f"• 💰 Entry fee: {info['fee']}")
                st.write(f"• ⏰ Timing: {info['time']}")
                st.write(f"• ⏱️ Duration: {info['duration']}")
                st.write("---")
    
    with col2:
        st.write("**Quick Search**")
        search_place = st.text_input("🔍 Search for a place:", key="search_attraction")
        
        if search_place:
            # Simple search through all attractions
            found = False
            for category, places in attractions_data.items():
                for place, info in places.items():
                    if search_place.lower() in place.lower():
                        st.success(f"Found: **{place}**")
                        st.write(f"💰 Entry fee: {info['fee']}")
                        st.write(f"⏰ Timing: {info['time']}")
                        st.write(f"⏱️ Duration: {info['duration']}")
                        st.write(f"🏷️ Category: {category}")
                        found = True
                        break
                if found:
                    break
            
            if not found:
                st.warning("🔍 Place not found in database. Try searching online or ask locals!")
        
        st.write("---")
        st.write("**Photography Tips**")
        photo_tips = st.selectbox(
            "Select location type:",
            ["Temples", "Museums", "Durbar Squares", "Natural sites"],
            key="photo_tips"
        )
        
        tips_data = {
            "Temples": "• Photography may be restricted inside\n• Ask permission before photographing people\n• Remove shoes before entering\n• Best light: early morning or late afternoon",
            "Museums": "• Photography often prohibited or requires extra fee\n• No flash photography usually\n• Check with staff first",
            "Durbar Squares": "• Great for architecture photography\n• Early morning for fewer crowds\n• Respect ongoing religious ceremonies\n• Wide-angle lens recommended",
            "Natural sites": "• Golden hour lighting is best\n• Bring extra batteries (cold weather)\n• Respect wildlife and environment\n• Weather can change quickly in mountains"
        }
        
        st.info(tips_data[photo_tips])

with tab3:
    st.subheader("🍜 Local Food & Cuisine")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Traditional Nepali Dishes**")
        food_category = st.selectbox(
            "Choose food category:",
            ["Main Dishes", "Snacks & Street Food", "Desserts", "Beverages", "Regional Specialties"],
            key="food_cat"
        )
        
        food_data = {
            "Main Dishes": {
                "Dal Bhat": {"price": "NPR 200-500", "desc": "Rice with lentil soup, vegetables, pickle - Nepal's staple food", "spice": "Mild"},
                "Momos": {"price": "NPR 150-300", "desc": "Steamed or fried dumplings with meat or vegetables", "spice": "Mild to Medium"},
                "Thukpa": {"price": "NPR 200-400", "desc": "Tibetan noodle soup with vegetables or meat", "spice": "Mild"},
                "Sekuwa": {"price": "NPR 300-600", "desc": "Grilled meat skewers (chicken, mutton, or buff)", "spice": "Medium to Hot"},
                "Newari Khaja Set": {"price": "NPR 400-800", "desc": "Traditional Newari feast with multiple dishes", "spice": "Varies"}
            },
            "Snacks & Street Food": {
                "Chatamari": {"price": "NPR 100-200", "desc": "Nepali pizza - rice crepe with toppings", "spice": "Mild"},
                "Pani Puri": {"price": "NPR 50-100", "desc": "Crispy shells filled with spiced water", "spice": "Medium to Hot"},
                "Choila": {"price": "NPR 200-400", "desc": "Spiced grilled meat (usually buff or chicken)", "spice": "Hot"},
                "Yomari": {"price": "NPR 50-100", "desc": "Steamed dumpling filled with sesame and jaggery", "spice": "Sweet"},
                "Samay Baji": {"price": "NPR 300-500", "desc": "Newari snack platter with beaten rice and accompaniments", "spice": "Varies"}
            },
            "Desserts": {
                "Juju Dhau": {"price": "NPR 100-200", "desc": "King of yogurt - creamy sweet yogurt from Bhaktapur", "spice": "Sweet"},
                "Rasgulla": {"price": "NPR 50-100", "desc": "Spongy cottage cheese balls in sugar syrup", "spice": "Sweet"},
                "Kheer": {"price": "NPR 80-150", "desc": "Rice pudding with milk, sugar, and nuts", "spice": "Sweet"},
                "Sel Roti": {"price": "NPR 30-60", "desc": "Traditional ring-shaped rice bread, sweet and crispy", "spice": "Sweet"}
            },
            "Beverages": {
                "Chiya (Tea)": {"price": "NPR 20-50", "desc": "Spiced milk tea - Nepal's most popular drink", "spice": "Mild spices"},
                "Lassi": {"price": "NPR 80-150", "desc": "Yogurt-based drink, sweet or salty", "spice": "None"},
                "Tongba": {"price": "NPR 200-400", "desc": "Traditional fermented millet drink (alcoholic)", "spice": "None"},
                "Raksi": {"price": "NPR 150-300", "desc": "Traditional distilled alcoholic beverage", "spice": "Strong"}
            },
            "Regional Specialties": {
                "Gundruk": {"price": "NPR 150-300", "desc": "Fermented leafy vegetable soup - mountain specialty", "spice": "Medium"},
                "Dhido": {"price": "NPR 100-200", "desc": "Traditional porridge made from buckwheat or millet flour", "spice": "Mild"},
                "Sukuti": {"price": "NPR 300-600", "desc": "Dried meat jerky, often buffalo or goat", "spice": "Medium to Hot"},
                "Kachila": {"price": "NPR 400-700", "desc": "Raw minced buffalo meat with spices (Newari delicacy)", "spice": "Hot"}
            }
        }
        
        if food_category in food_data:
            st.write(f"**{food_category}:**")
            for dish, info in food_data[food_category].items():
                st.write(f"**{dish}**")
                st.write(f"• 💰 Price range: {info['price']}")
                st.write(f"• 🌶️ Spice level: {info['spice']}")
                st.write(f"• 📝 Description: {info['desc']}")
                st.write("---")
    
    with col2:
        st.write("**Restaurant Finder**")
        area = st.selectbox(
            "Choose area:",
            ["Thamel", "Kathmandu Durbar Square", "Patan", "Bhaktapur", "Pokhara", "Chitwan"],
            key="restaurant_area"
        )
        
        restaurant_type = st.selectbox(
            "Restaurant type:",
            ["Traditional Nepali", "Newari Cuisine", "Tibetan", "International", "Street Food", "Fine Dining"],
            key="restaurant_type"
        )
        
        if st.button("Find Restaurants", key="find_restaurants"):
            # Sample restaurant recommendations
            restaurants = {
                "Thamel": {
                    "Traditional Nepali": ["Nepali Chulo", "Bhojan Griha", "Thakali Kitchen"],
                    "Newari Cuisine": ["Honacha", "Newa Lahana", "Krishna Arpan"],
                    "International": ["Fire and Ice", "Roadhouse Cafe", "Cafe Mitra"]
                },
                "Pokhara": {
                    "Traditional Nepali": ["Moondance Restaurant", "Busy Bee Cafe", "Fresh Elements"],
                    "International": ["Mike's Restaurant", "Caffe Concerto", "German Bakery"]
                }
            }
            
            if area in restaurants and restaurant_type in restaurants[area]:
                st.success(f"**Recommended {restaurant_type} restaurants in {area}:**")
                for restaurant in restaurants[area][restaurant_type]:
                    st.write(f"• {restaurant}")
            else:
                st.info(f"Search Google Maps for '{restaurant_type} restaurants in {area}' for current options.")
        
        st.write("---")
        st.write("**Dietary Restrictions**")
        dietary = st.selectbox(
            "Select dietary preference:",
            ["Vegetarian", "Vegan", "Halal", "Gluten-free", "No spicy food"],
            key="dietary"
        )
        
        dietary_info = {
            "Vegetarian": "Nepal is very vegetarian-friendly!\n• Look for 'Shakahari' signs\n• Dal Bhat is usually vegetarian\n• Many restaurants have veg sections\n• Say: 'Maasu chhaaina' (no meat)",
            "Vegan": "Increasingly available in tourist areas:\n• Ask about ghee and dairy\n• Traditional dal is often vegan\n• Specify 'no dairy products'\n• Say: 'Dudh ra ghiu chhaaina' (no milk and ghee)",
            "Halal": "Available in Muslim areas:\n• Look for 'Halal' signs\n• Many restaurants serve halal meat\n• Ask: 'Halal ho?' (Is it halal?)\n• Avoid places serving pork/alcohol",
            "Gluten-free": "Limited but possible:\n• Rice-based dishes are safe\n• Dal (lentil soup) is usually OK\n• Avoid wheat roti/bread\n• Ask about ingredients: 'Gluten chha?'",
            "No spicy food": "Common request:\n• Say: 'Piro nabanaunus' (don't make it spicy)\n• Ask for 'mild' or 'no chili'\n• Tourist restaurants understand this\n• Start with mild dishes first"
        }
        
        st.info(dietary_info[dietary])

with tab4:
    st.subheader("📋 Rules & Cultural Customs")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Cultural Etiquette**")
        etiquette_topic = st.selectbox(
            "Choose topic:",
            ["Religious Sites", "Greetings & Social", "Dining Customs", "Photography", "Shopping & Bargaining"],
            key="etiquette_topic"
        )
        
        etiquette_info = {
            "Religious Sites": "🛕 **DO:**\n• Remove shoes before entering\n• Dress modestly (cover shoulders/knees)\n• Walk clockwise around stupas\n• Be quiet and respectful\n\n❌ **DON'T:**\n• Point feet toward altars\n• Touch religious objects\n• Wear leather items inside\n• Take photos without permission",
            
            "Greetings & Social": "🛕 **DO:**\n• Say 'Namaste' with palms together\n• Use both hands when giving/receiving\n• Respect elders and monks\n• Accept hospitality graciously\n\n❌ **DON'T:**\n• Use left hand for eating/greeting\n• Point with index finger\n• Touch someone's head\n• Show sole of your feet",
            
            "Dining Customs": "🛕 **DO:**\n• Eat with right hand only\n• Wash hands before/after meals\n• Try everything offered\n• Finish what's on your plate\n\n❌ **DON'T:**\n• Eat beef (cows are sacred)\n• Share food from your plate\n• Touch others' food\n• Waste food",
            
            "Photography": "🛕 **DO:**\n• Ask permission for portraits\n• Respect 'no photography' signs\n• Be discreet during ceremonies\n• Offer to share photos\n\n❌ **DON'T:**\n• Photograph without asking\n• Use flash in temples\n• Photograph military/police\n• Intrude on private moments",
            
            "Shopping & Bargaining": "🛕 **DO:**\n• Bargain politely and smile\n• Start at 30-50% of asking price\n• Shop around first\n• Buy from registered shops\n\n❌ **DON'T:**\n• Get angry while bargaining\n• Buy antiques without permits\n• Rush negotiations\n• Ignore quality for price"
        }
        
        st.info(etiquette_info[etiquette_topic])
    
    with col2:
        st.write("**Travel Regulations**")
        
        regulation_type = st.selectbox(
            "Select information:",
            ["Visa Requirements", "Permits & Restrictions", "Health & Safety", "Legal Guidelines"],
            key="regulation_type"
        )
        
        regulation_info = {
            "Visa Requirements": "📝 **Tourist Visa:**\n• 15 days: USD 30\n• 30 days: USD 50\n• 90 days: USD 125\n• Available on arrival or online\n• Passport valid for 6+ months\n• 2 passport photos needed\n• Can extend up to 150 days/year",
            
            "Permits & Restrictions": "🏷️ **Special Permits:**\n• ACAP for Annapurna: NPR 3,000\n• TIMS card for trekking: NPR 2,000\n• Sagarmatha Park: NPR 3,000\n• Restricted areas need special permits\n• Some border areas off-limits\n• Register with local police in remote areas",
            
            "Health & Safety": "⚕️ **Health Precautions:**\n• Altitude sickness above 2,500m\n• Drink bottled/boiled water only\n• Avoid raw vegetables\n• Get travel insurance\n• Hepatitis A/B vaccination recommended\n• Japanese encephalitis in Terai",
            
            "Legal Guidelines": "⚖️ **Important Laws:**\n• No drugs - very strict penalties\n• No gambling (except casinos)\n• Respect national symbols\n• No proselytizing/conversion\n• Register at police in remote areas\n• Keep passport copy always"
        }
        
        st.warning(regulation_info[regulation_type])
        
        st.write("---")
        st.write("**Emergency Contacts**")
        st.error(
            """
            🚑 **Emergency Numbers:**
            • Police: 100
            • Fire: 101
            • Ambulance: 102
            • Tourist Police: 01-4247041
            • Tourist Helpline: 1144
            """
        )

with tab5:
    st.subheader("💱 Currency Exchange")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Exchange Rates**")
        st.info(
            """
            💱 **Current Approximate Rates (NPR):**
            • 1 USD = 130-135 NPR
            • 1 EUR = 140-145 NPR
            • 1 GBP = 160-165 NPR
            • 1 INR = 1.6 NPR
            • 100 JPY = 90-95 NPR
            
            ⚠️ Rates change daily - check current rates!
            """
        )
        
        st.write("**Money Exchange Tips**")
        st.success(
            """
            ✅ **Best Practices:**
            • Exchange at authorized dealers only
            • Keep all exchange receipts
            • Count money carefully
            • Thamel has best rates in Kathmandu
            • Banks offer official rates
            • Avoid black market exchanges
            """
        )
    
    with col2:
        st.write("**ATM & Payment Methods**")
        
        area_selection = st.selectbox(
            "Select area for ATM info:",
            ["Kathmandu", "Pokhara", "Chitwan", "Bhaktapur", "Remote Areas"],
            key="atm_area"
        )
        
        atm_info = {
            "Kathmandu": "🏧 **ATM Availability:**\n• Abundant ATMs everywhere\n• Most accept international cards\n• Daily limit: NPR 35,000-50,000\n• Fee: NPR 200-500 per transaction\n\n💳 **Cards Accepted:**\n• Visa, Mastercard widely accepted\n• Many hotels/restaurants take cards\n• Some shops accept cards",
            
            "Pokhara": "🏧 **ATM Availability:**\n• Good ATM network\n• Concentrated in Lakeside area\n• Same limits as Kathmandu\n\n💳 **Cards Accepted:**\n• Tourist areas accept cards\n• Local restaurants prefer cash",
            
            "Remote Areas": "⚠️ **Limited Access:**\n• Very few or no ATMs\n• Carry enough cash\n• Cards rarely accepted\n• Plan cash needs carefully\n• Exchange before traveling"
        }
        
        default_info = "🏧 **ATM Network:**\n• Standard Chartered, Nabil, Global IME\n• Himalayan Bank, NIC Asia\n• Most accept international cards\n• Check with your bank about fees"
        
        st.info(atm_info.get(area_selection, default_info))

with tab6:
    st.subheader("🌤️ Weather Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Seasonal Guide**")
        season = st.selectbox(
            "Select season:",
            ["Spring (Mar-May)", "Summer/Monsoon (Jun-Aug)", "Autumn (Sep-Nov)", "Winter (Dec-Feb)"],
            key="season"
        )
        
        weather_info = {
            "Spring (Mar-May)": "🌸 **Spring Weather:**\n• Temperature: 15-25°C\n• Clear mountain views\n• Rhododendrons blooming\n• Perfect for trekking\n• Occasional rain\n\n👕 **What to pack:**\n• Light layers\n• Rain jacket\n• Comfortable walking shoes\n• Sunscreen",
            
            "Summer/Monsoon (Jun-Aug)": "🌧️ **Monsoon Weather:**\n• Temperature: 20-30°C\n• Heavy rainfall\n• Cloudy mountain views\n• Lush green landscapes\n• Risk of landslides\n\n👕 **What to pack:**\n• Waterproof gear\n• Quick-dry clothes\n• Good rain boots\n• Umbrella",
            
            "Autumn (Sep-Nov)": "🍂 **Autumn Weather:**\n• Temperature: 10-25°C\n• Crystal clear views\n• Stable weather\n• Best trekking season\n• Festival time\n\n👕 **What to pack:**\n• Warm layers\n• Light jacket\n• Trekking boots\n• Camera for views!",
            
            "Winter (Dec-Feb)": "❄️ **Winter Weather:**\n• Temperature: 2-18°C\n• Cold mornings/nights\n• Clear, sunny days\n• Great visibility\n• Snow at higher altitudes\n\n👕 **What to pack:**\n• Warm clothes\n• Heavy jacket\n• Gloves and hat\n• Thermal underwear"
        }
        
        st.info(weather_info[season])
    
    with col2:
        st.write("**Regional Weather**")
        region = st.selectbox(
            "Select region:",
            ["Kathmandu Valley", "Pokhara", "Everest Region", "Annapurna Region", "Terai (Chitwan)"],
            key="weather_region"
        )
        
        regional_weather = {
            "Kathmandu Valley": "🏢 **Kathmandu (1400m):**\n• Moderate temperatures year-round\n• Pollution can affect visibility\n• Cool winters, warm summers\n• Monsoon: Jun-Sep\n\n🌡️ **Monthly averages:**\n• Jan: 2-18°C\n• Apr: 14-26°C\n• Jul: 20-29°C\n• Oct: 11-25°C",
            
            "Pokhara": "🏞️ **Pokhara (800m):**\n• Warmer than Kathmandu\n• Higher rainfall\n• Humid summers\n• Pleasant winters\n\n🌡️ **Monthly averages:**\n• Jan: 8-20°C\n• Apr: 18-28°C\n• Jul: 24-31°C\n• Oct: 16-27°C",
            
            "Everest Region": "🏔️ **High Altitude:**\n• Extreme temperature variations\n• Very cold nights\n• Strong winds possible\n• Weather changes rapidly\n\n⚠️ **Altitude warnings:**\n• Base Camp: -15 to 15°C\n• Altitude sickness risk\n• Proper gear essential",
            
            "Terai (Chitwan)": "🌴 **Lowlands (200m):**\n• Hot, humid summers\n• Pleasant winters\n• Heavy monsoon rains\n• Wildlife activity varies\n\n🌡️ **Monthly averages:**\n• Jan: 8-23°C\n• Apr: 22-35°C\n• Jul: 27-35°C\n• Oct: 20-32°C"
        }
        
        st.info(regional_weather.get(region, "Select a region for weather info"))
        
        st.write("---")
        st.write("**Best Travel Times**")
        st.success(
            """
            📅 **Recommended Seasons:**
            • 🌿 **Trekking:** Sep-Nov, Mar-May
            • 🏞️ **Wildlife:** Oct-Mar
            • 🎄 **Festivals:** Oct-Nov
            • 💰 **Budget travel:** Jun-Aug
            • 📷 **Photography:** Oct-Dec
            """
        )
