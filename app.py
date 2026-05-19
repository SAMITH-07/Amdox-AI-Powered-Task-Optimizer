import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time

# Set up page config
st.set_page_config(
    page_title="Amdox AI-Powered Task Optimizer",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Glassmorphic & Modern Dark Aesthetics
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');
    
    /* Base styling overrides */
    html, body, [class*="css"], .stApp {
        font-family: 'Outfit', sans-serif !important;
        background-color: #0b0f19 !important;
        color: #f1f5f9 !important;
    }
    
    /* Neon Glow Header */
    .title-container {
        text-align: center;
        padding: 2.5rem 1.5rem;
        background: radial-gradient(circle at top, rgba(127, 0, 255, 0.15) 0%, rgba(11, 15, 25, 0) 70%);
        border-radius: 20px;
        margin-bottom: 2rem;
        border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    .title-gradient {
        background: linear-gradient(135deg, #a855f7 0%, #3b82f6 50%, #06b6d4 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 800;
        font-size: 3.5rem !important;
        letter-spacing: -1px;
        margin: 0;
        text-shadow: 0 0 40px rgba(168, 85, 247, 0.25);
    }
    
    .subtitle-text {
        color: #94a3b8;
        font-size: 1.25rem;
        font-weight: 300;
        margin-top: 0.5rem;
        letter-spacing: 0.2px;
    }
    
    /* Premium Glassmorphism Cards */
    .glass-card {
        background: rgba(30, 41, 59, 0.3) !important;
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 18px !important;
        padding: 25px !important;
        box-shadow: 0 10px 30px 0 rgba(0, 0, 0, 0.4) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        margin-bottom: 20px;
    }
    
    .glass-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 15px 35px 0 rgba(168, 85, 247, 0.15) !important;
        border-color: rgba(168, 85, 247, 0.3) !important;
    }
    
    /* Metric Value enhancements */
    [data-testid="stMetricValue"] {
        font-family: 'Space Grotesk', sans-serif !important;
        font-weight: 700;
        color: #ffffff !important;
    }
    
    [data-testid="stMetric"] {
        background: rgba(30, 41, 59, 0.2) !important;
        backdrop-filter: blur(8px);
        border: 1px solid rgba(255, 255, 255, 0.05) !important;
        border-radius: 14px !important;
        padding: 15px !important;
        border-left: 5px solid #a855f7 !important;
    }
    
    /* Glowing Action Buttons */
    .stButton>button {
        background: linear-gradient(90deg, #a855f7 0%, #3b82f6 100%) !important;
        color: #ffffff !important;
        border: none !important;
        padding: 12px 28px !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        font-family: 'Space Grotesk', sans-serif !important;
        letter-spacing: 0.5px !important;
        box-shadow: 0 4px 20px rgba(168, 85, 247, 0.3) !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton>button:hover {
        transform: scale(1.02) !important;
        box-shadow: 0 6px 25px rgba(59, 130, 246, 0.5) !important;
    }
    
    /* Tabs styling overrides */
    .stTabs [data-baseweb="tab-list"] {
        gap: 15px;
        background-color: transparent;
        border-bottom: 1px solid rgba(255, 255, 255, 0.05) !important;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: rgba(255, 255, 255, 0.01) !important;
        border: 1px solid rgba(255, 255, 255, 0.03) !important;
        border-radius: 12px 12px 0 0 !important;
        padding: 12px 24px !important;
        color: #94a3b8 !important;
        font-weight: 500;
        transition: all 0.2s ease-in-out;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        color: #3b82f6 !important;
        background-color: rgba(59, 130, 246, 0.05) !important;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: rgba(168, 85, 247, 0.1) !important;
        border-bottom: 2px solid #a855f7 !important;
        color: #ffffff !important;
        font-weight: 600;
        box-shadow: 0 -4px 15px rgba(168, 85, 247, 0.05);
    }
    
    /* Section Headers */
    .section-header {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 1.8rem;
        background: linear-gradient(90deg, #ffffff 0%, #cbd5e1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1.25rem;
        border-left: 4px solid #3b82f6;
        padding-left: 12px;
    }

    /* Subheaders */
    .subsection-header {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 600;
        font-size: 1.3rem;
        color: #e2e8f0;
        margin-bottom: 0.75rem;
    }
    
    /* Sidebar aesthetic */
    [data-testid="stSidebar"] {
        background-color: #080b12 !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05) !important;
    }

    /* Footer styling */
    .footer-text {
        text-align: center;
        color: #64748b;
        font-size: 0.9rem;
        margin-top: 3rem;
        padding-top: 1.5rem;
        border-top: 1px solid rgba(255, 255, 255, 0.05);
    }
</style>
""", unsafe_allow_html=True)

# Helper function to generate mock historical data
@st.cache_data
def get_mock_data():
    np.random.seed(42)
    start_date = datetime.now() - timedelta(days=30)
    dates = [start_date + timedelta(days=i) for i in range(31)]
    
    # 0 = Severely Stressed, 100 = Extremely Happy/Optimal
    mood_indices = [
        int(60 + 15 * np.sin(i / 3) + np.random.normal(0, 5)) for i in range(31)
    ]
    # Ensure range is 0 to 100
    mood_indices = [max(10, min(100, x)) for x in mood_indices]
    
    # Productivity index (0 to 100) - correlated with mood but with noise
    productivity_indices = [
        max(10, min(100, int(x * 0.8 + 10 + np.random.normal(0, 8)))) for x in mood_indices
    ]
    
    df = pd.DataFrame({
        "Date": dates,
        "Mood_Index": mood_indices,
        "Productivity_Index": productivity_indices
    })
    return df

mock_history_df = get_mock_data()

# ----------------- SIDEBAR CONFIGURATION -----------------
st.sidebar.markdown("""
<div style="text-align: center; padding-bottom: 20px;">
    <h2 style="font-family: 'Space Grotesk', sans-serif; color: #a855f7; font-weight: 700; margin-bottom: 0;">Amdox</h2>
    <span style="font-size: 0.85rem; color: #64748b; letter-spacing: 1px;">AI TASK OPTIMIZER</span>
</div>
""", unsafe_allow_html=True)

app_mode = st.sidebar.radio(
    "Select Navigation Portal",
    ["👤 Employee Portal", "📊 HR & Management Dashboard", "🛡️ Privacy Center"]
)

st.sidebar.markdown("---")
st.sidebar.subheader("User Status")
current_user = st.sidebar.selectbox("Active Employee profile", ["Dhanavath S. (Product Dev)", "Neha K. (UX Research)", "Vikram R. (Engineering)"])
st.sidebar.info(f"Connected: Secure TLS 1.3\nRole: {current_user.split('(')[1][:-1]}")

# ----------------- BRANDING HEADER -----------------
st.markdown("""
<div class="title-container">
    <p class="title-gradient">Amdox AI-Powered Task Optimizer</p>
    <p class="subtitle-text">Empathetic productivity management leveraging real-time sentiment analysis and mood-aligned task allocation.</p>
</div>
""", unsafe_allow_html=True)

# ----------------- PORTAL 1: EMPLOYEE PORTAL -----------------
if app_mode == "👤 Employee Portal":
    
    # Overall welcome metrics
    col_w1, col_w2, col_w3 = st.columns(3)
    with col_w1:
        st.metric("Logged In User", current_user.split(" (")[0], "Engineering Dept")
    with col_w2:
        st.metric("Latest Mood Score", "74/100", "+3.5% (vs yesterday)")
    with col_w3:
        st.metric("Daily Focus Target", "4 Hours", "2.5h completed")
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Create Tabs inside Employee Portal
    tab_emotion, tab_tasks, tab_history = st.tabs([
        "🧠 Real-Time Emotion Detection", 
        "📋 Personalized Task Recommendations", 
        "📈 Personal Well-being Trends"
    ])
    
    # --- TAB 1: EMOTION DETECTION ---
    with tab_emotion:
        st.markdown('<p class="section-header">Multimodal Emotion Assessment</p>', unsafe_allow_html=True)
        st.write("Amdox captures textual, visual, and verbal sentiments to comprehensively identify your current cognitive state and support your well-being.")
        
        col_em1, col_em2 = st.columns(2)
        
        with col_em1:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown('<p class="subsection-header">📝 Textual Sentiment Input</p>', unsafe_allow_html=True)
            user_text = st.text_area(
                "How is your workload today? Express your thoughts briefly:",
                placeholder="e.g., I feel a bit overwhelmed with the new backlog deadlines, but eager to get it done."
            )
            
            # Text Sentiment Analysis Engine (custom keyword-based rules for accurate mapping)
            sentiment_score = 50
            detected_mood = "Neutral / Focused"
            stress_level = "Medium"
            emotions_breakdown = {"Calm": 25, "Happy": 25, "Anxious": 25, "Frustrated": 25}
            
            if user_text:
                text_lower = user_text.lower()
                
                # Check keywords
                happy_keywords = ["happy", "good", "excited", "eager", "awesome", "great", "glad", "love", "productive"]
                stressed_keywords = ["overwhelmed", "stressed", "burnout", "deadline", "exhausted", "tired", "pressure", "heavy"]
                anxious_keywords = ["anxious", "worried", "nervous", "scared", "unsure", "hesitant", "afraid"]
                angry_keywords = ["angry", "frustrated", "annoyed", "mad", "irritated", "stuck", "bug", "hate"]
                calm_keywords = ["calm", "relaxed", "peaceful", "fine", "ok", "chill", "neutral", "stable"]
                
                happy_hits = sum(1 for w in happy_keywords if w in text_lower)
                stressed_hits = sum(1 for w in stressed_keywords if w in text_lower)
                anxious_hits = sum(1 for w in anxious_keywords if w in text_lower)
                angry_hits = sum(1 for w in angry_keywords if w in text_lower)
                calm_hits = sum(1 for w in calm_keywords if w in text_lower)
                
                total_hits = happy_hits + stressed_hits + anxious_hits + angry_hits + calm_hits
                
                if total_hits > 0:
                    happy_pct = int((happy_hits / total_hits) * 100)
                    stressed_pct = int((stressed_hits / total_hits) * 100)
                    anxious_pct = int((anxious_hits / total_hits) * 100)
                    angry_pct = int((angry_hits / total_hits) * 100)
                    calm_pct = int((calm_hits / total_hits) * 100)
                    
                    emotions_breakdown = {
                        "Happy / Energetic": happy_pct,
                        "Stressed / Overwhelmed": stressed_pct,
                        "Anxious / Uncertain": anxious_pct,
                        "Frustrated / Impatient": angry_pct,
                        "Calm / Focused": calm_pct
                    }
                    
                    # Choose primary mood
                    primary_mood = max(emotions_breakdown, key=emotions_breakdown.get)
                    detected_mood = primary_mood
                    
                    if primary_mood == "Stressed / Overwhelmed":
                        sentiment_score = 25
                        stress_level = "High"
                    elif primary_mood == "Anxious / Uncertain":
                        sentiment_score = 35
                        stress_level = "High"
                    elif primary_mood == "Frustrated / Impatient":
                        sentiment_score = 20
                        stress_level = "High"
                    elif primary_mood == "Happy / Energetic":
                        sentiment_score = 90
                        stress_level = "Low"
                    elif primary_mood == "Calm / Focused":
                        sentiment_score = 75
                        stress_level = "Low"
                else:
                    emotions_breakdown = {"Calm / Focused": 40, "Happy / Energetic": 30, "Stressed / Overwhelmed": 15, "Frustrated / Impatient": 15}
                    detected_mood = "Balanced / Focused"
                    stress_level = "Low"
                    sentiment_score = 65
                    
            if st.button("Run Text Sentiment Analysis"):
                with st.spinner("Parsing text sentiment vectors..."):
                    time.sleep(0.8)
                    st.success("Text sentiment processed successfully!")
                    
                    st.markdown(f"**Primary Detected Mood**: `{detected_mood}`")
                    st.markdown(f"**Calculated Mental Well-being Index**: `{sentiment_score}/100`")
                    st.markdown(f"**Current Workplace Stress Level**: `{stress_level}`")
                    
                    # Custom Gauge Indicator
                    fig_g = go.Figure(go.Indicator(
                        mode = "gauge+number",
                        value = sentiment_score,
                        domain = {'x': [0, 1], 'y': [0, 1]},
                        title = {'text': "Well-being Index Score"},
                        gauge = {
                            'axis': {'range': [0, 100]},
                            'bar': {'color': "#a855f7"},
                            'steps': [
                                {'range': [0, 40], 'color': "rgba(239, 68, 68, 0.3)"},
                                {'range': [40, 70], 'color': "rgba(234, 179, 8, 0.3)"},
                                {'range': [70, 100], 'color': "rgba(34, 197, 94, 0.3)"}
                            ],
                            'threshold': {
                                'line': {'color': "white", 'width': 4},
                                'thickness': 0.75,
                                'value': sentiment_score
                            }
                        }
                    ))
                    fig_g.update_layout(template="plotly_dark", height=230, margin=dict(t=30, b=0, l=10, r=10))
                    st.plotly_chart(fig_g, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Voice Audio Simulation
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown('<p class="subsection-header">🎙️ Speech / Voice Analysis</p>', unsafe_allow_html=True)
            st.write("Upload a voice reflection snippet to gauge speech rate, pitch variance, and vocal jitter indicators of burnout.")
            voice_file = st.file_uploader("Upload vocal clip (WAV/MP3)", type=["wav", "mp3"])
            
            if voice_file:
                with st.spinner("Analyzing vocal frequencies..."):
                    time.sleep(1.2)
                    st.success("Voice profile processed!")
                    st.json({
                        "Sampling Frequency": "44.1 kHz",
                        "Pitch Mean": "184 Hz (Balanced)",
                        "Jitter (absolute)": "0.15% (Low Stress Indicator)",
                        "Shimmer (db)": "0.34 dB",
                        "Speech Speed": "130 WPM (Steady)",
                        "Vocal Emotion Class": "Calm & Stable"
                    })
            else:
                if st.button("Simulate Voice Assessment"):
                    with st.spinner("Simulating live voice stream..."):
                        time.sleep(1.0)
                        st.info("Analysis Complete: Vocal metrics indicate **Balanced & Calm** expression. Normal pitch variation detected.")
            st.markdown('</div>', unsafe_allow_html=True)
            
        with col_em2:
            st.markdown('<div class="glass-card" style="height: 100%;">', unsafe_allow_html=True)
            st.markdown('<p class="subsection-header">📷 Live Camera Facial Expression Recognition</p>', unsafe_allow_html=True)
            st.write("Capture your work posture and facial muscle keypoints to measure fatigue and active emotion markers.")
            
            camera_img = st.camera_input("Snapshot face for analysis")
            
            if camera_img:
                st.success("Image successfully captured! Analyzing facial landmarks...")
                with st.spinner("Calculating facial vector coordinates..."):
                    time.sleep(1.2)
                    
                # Create structured columns for face results
                col_f1, col_f2 = st.columns(2)
                with col_f1:
                    st.image(camera_img, caption="Analyzed Capture", width=220)
                with col_f2:
                    st.markdown("""
                    **Facial Analytics Report**:
                    * **Detected Emotion**: `Happy / Confident`
                    * **Visual Fatigue Level**: `12% (Negligible)`
                    * **Engagement Score**: `88% (Highly Active)`
                    * **Keypoints Plotted**: `68 landmark vectors`
                    """)
                    
                    # Display simple simulated confidence table
                    chart_data = pd.DataFrame({
                        "Emotion": ["Happy", "Neutral", "Surprised", "Tired", "Stressed"],
                        "Confidence (%)": [84, 10, 3, 2, 1]
                    })
                    fig_face = px.bar(chart_data, y="Emotion", x="Confidence (%)", orientation="h", color="Confidence (%)", color_continuous_scale="Purples")
                    fig_face.update_layout(template="plotly_dark", height=150, showlegend=False, margin=dict(t=0, b=0, l=0, r=0), coloraxis_showscale=False)
                    st.plotly_chart(fig_face, use_container_width=True)
            else:
                st.info("💡 Tip: Click 'Allow Camera' and take a quick snapshot to run the visual model simulation. We will display face mesh indicators.")
                
                # Mock face analysis data representation
                st.markdown("""
                *Once captured, our model will extract:*
                * *Inter-pupillary distance & blink-rate ratio*
                * *Mouth curve coefficient (Smiling/Neutral)*
                * *Brow-furrow tension indices (Stress monitoring)*
                """)
                # Let's generate a mock Plotly visual skeleton representation to look premium
                t = np.linspace(0, 2*np.pi, 20)
                face_x = np.cos(t)
                face_y = np.sin(t)
                eye_l_x = [-0.3]
                eye_l_y = [0.3]
                eye_r_x = [0.3]
                eye_r_y = [0.3]
                smile_x = np.linspace(-0.4, 0.4, 10)
                smile_y = smile_x**2 - 0.2
                
                fig_mock_mesh = go.Figure()
                fig_mock_mesh.add_trace(go.Scatter(x=face_x, y=face_y, mode="lines+markers", name="Face Contour", line=dict(color="#3b82f6", dash="dash")))
                fig_mock_mesh.add_trace(go.Scatter(x=eye_l_x, y=eye_l_y, mode="markers", marker=dict(size=14, color="#a855f7"), name="Left Eye"))
                fig_mock_mesh.add_trace(go.Scatter(x=eye_r_x, y=eye_r_y, mode="markers", marker=dict(size=14, color="#a855f7"), name="Right Eye"))
                fig_mock_mesh.add_trace(go.Scatter(x=smile_x, y=smile_y, mode="lines", line=dict(color="#06b6d4", width=3), name="Smiling Vector"))
                fig_mock_mesh.update_layout(
                    title="Simulated Facial Vector Skeleton",
                    template="plotly_dark", 
                    height=200, 
                    xaxis=dict(visible=False), 
                    yaxis=dict(visible=False),
                    showlegend=False,
                    margin=dict(t=30, b=0, l=0, r=0)
                )
                st.plotly_chart(fig_mock_mesh, use_container_width=True)
                
            st.markdown('</div>', unsafe_allow_html=True)
            
    # --- TAB 2: TASK RECOMMENDATIONS ---
    with tab_tasks:
        st.markdown('<p class="section-header">Mood-Aligned Task Recommendation Engine</p>', unsafe_allow_html=True)
        st.write("Amdox dynamically adjusts your daily project workload by suggesting tasks optimized to match your current cognitive state.")
        
        # Mood selector for testing different mock recommendations
        user_mood_test = st.selectbox(
            "Select current evaluated emotional state (simulates real-time detection feedback):",
            ["Happy & Energetic", "Stressed / Overwhelmed", "Frustrated / Stuck", "Calm & Focused"]
        )
        
        # Display recommendations
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown(f"<h3 style='font-family: \"Space Grotesk\", sans-serif; color: #a855f7;'>Engine Recommendation Set for: {user_mood_test}</h3>", unsafe_allow_html=True)
        
        if user_mood_test == "Happy & Energetic":
            st.success("🚀 Your energy levels are high! Perfect time to tackle high-impact, creative, or collaborative milestones.")
            
            t1 = st.checkbox("🎯 **Lead the Department Brainstorming Session** (45 mins) - *Collaboration focus*")
            t2 = st.checkbox("💻 **Deep-Focus Coding Block**: Build Core API Framework (90 mins) - *High cognitive task*")
            t3 = st.checkbox("🗣️ **Client Presentation & Pitch Review** (30 mins) - *High social engagement*")
            t4 = st.checkbox("📈 **Strategize Q3 Tech Roadmap** (60 mins) - *Visionary thinking*")
            
        elif user_mood_test == "Stressed / Overwhelmed":
            st.warning("🧘 Your stress markers are elevated. Amdox suggests gentle, low-pressure tasks combined with mindfulness micro-breaks.")
            
            st.info("💡 **Amdox Breathing Assist Widget Active:** Try **Box Breathing (4-4-4-4)**: Inhale for 4s, Hold for 4s, Exhale for 4s, Hold for 4s. Repeat 3 times.")
            
            t1 = st.checkbox("🧘 **Take a 10-Minute Stretch & Box-Breathing Break** - *Wellness recommendation*")
            t2 = st.checkbox("📂 **Routine Admin Work**: Organize personal Jira board & backlog (30 mins) - *Low cognitive load*")
            t3 = st.checkbox("🧹 **Technical Documentation Update**: Clean up wiki guides (40 mins) - *Quiet solo task*")
            t4 = st.checkbox("🍵 **Hydration & Posture Check**: Walk to the cafeteria - *Physical relief*")
            
        elif user_mood_test == "Frustrated / Stuck":
            st.error("⚡ You are feeling stuck or frustrated. Let's redirect that physical energy to clear-headed tasks or active stress relief.")
            
            t1 = st.checkbox("🚶 **Outdoor Walking Walk** (10 mins) - *Change scenery to reset cortisol levels*")
            t2 = st.checkbox("🪲 **Isolated Bug Fixing**: Squash low-level CSS/alignment bugs (45 mins) - *Highly structured solo task*")
            t3 = st.checkbox("📝 **Venting Log / Journaling Reflection**: Write thoughts into Amdox private scratchpad - *Emotional discharge*")
            t4 = st.checkbox("🧹 **Workspace declutter**: Clear desk and desktop files (15 mins)")
            
        elif user_mood_test == "Calm & Focused":
            st.info("📝 You are in a highly balanced, productive state. Great time to achieve structured, detailed engineering milestones.")
            
            t1 = st.checkbox("💻 **Complex Bug Investigation**: Trace stack trace of memory leaks (90 mins) - *High analytical precision*")
            t2 = st.checkbox("🔬 **Code Review & PR Approvals**: Give feedback on peer submissions (45 mins)")
            t3 = st.checkbox("📝 **Write Comprehensive Unit Tests** for helper files (60 mins)")
            t4 = st.checkbox("📅 **One-on-One Brief Sync** with manager (15 mins)")
            
        st.markdown("<br>", unsafe_allow_html=True)
        st.write("Progress of recommended tasks completed:")
        st.progress(45)
        st.markdown('</div>', unsafe_allow_html=True)
        
    # --- TAB 3: PERSONAL HISTORY ---
    with tab_history:
        st.markdown('<p class="section-header">Personal Well-being & Mood Timeline</p>', unsafe_allow_html=True)
        st.write("Track your emotional journey and learn how your state correlates directly with your completed tasks and productivity metrics over the past 30 days.")
        
        # Historical Plotly Line Chart
        fig_line = go.Figure()
        fig_line.add_trace(go.Scatter(
            x=mock_history_df["Date"], 
            y=mock_history_df["Mood_Index"], 
            mode="lines+markers", 
            name="Mood Well-being Index (0-100)",
            line=dict(color="#a855f7", width=3),
            marker=dict(size=6, color="#06b6d4")
        ))
        fig_line.add_trace(go.Scatter(
            x=mock_history_df["Date"], 
            y=mock_history_df["Productivity_Index"], 
            mode="lines", 
            name="Productivity Level (0-100)",
            line=dict(color="#3b82f6", width=2, dash="dash")
        ))
        
        fig_line.update_layout(
            title="30-Day Personal Morale & Productivity Index Correlation",
            template="plotly_dark",
            xaxis_title="Date",
            yaxis_title="Score / Index Value",
            height=350,
            hovermode="x unified",
            margin=dict(t=50, b=30, l=10, r=10)
        )
        st.plotly_chart(fig_line, use_container_width=True)
        
        col_h1, col_h2 = st.columns(2)
        with col_h1:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown('<p class="subsection-header">🧠 AI Productivity Insights</p>', unsafe_allow_html=True)
            st.markdown("""
            Based on the correlation patterns from the past month:
            * **Peak State**: Your productivity index spikes to **85%** on days where your morning mood index starts above **75** (typically Tuesdays & Thursdays).
            * **Burnout Warning**: A sequential 3-day drop in mood below **55** occurred between May 4-7. During this time, task completion speeds decreased by **40%**.
            * **Smart Recommendation**: Scheduling complex coding tasks between **9:00 AM - 11:30 AM** when your calm/focused score is high leads to the fastest task completion with the lowest reported stress.
            """)
            st.markdown('</div>', unsafe_allow_html=True)
            
        with col_h2:
            st.markdown('<div class="glass-card" style="height: 100%;">', unsafe_allow_html=True)
            st.markdown('<p class="subsection-header">📊 Productivity Scatter Matrix</p>', unsafe_allow_html=True)
            
            fig_scatter = px.scatter(
                mock_history_df, 
                x="Mood_Index", 
                y="Productivity_Index", 
                trendline="ols",
                title="Direct Correlation: Morale Index vs. Productivity Index",
                labels={"Mood_Index": "Morale Index", "Productivity_Index": "Productivity Index"},
                color="Mood_Index",
                color_continuous_scale="Purples"
            )
            fig_scatter.update_layout(template="plotly_dark", height=230, margin=dict(t=40, b=0, l=0, r=0), coloraxis_showscale=False)
            st.plotly_chart(fig_scatter, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

# ----------------- PORTAL 2: HR DASHBOARD -----------------
elif app_mode == "📊 HR & Management Dashboard":
    
    st.markdown('<p class="section-header">Amdox Corporate Team Mood Analytics</p>', unsafe_allow_html=True)
    st.write("Aggregated team statistics help leaders spot macro-level stress trends, workload bottlenecks, and department morale in real-time, completely upholding individual privacy.")
    
    # Team Metrics
    col_hr1, col_hr2, col_hr3, col_hr4 = st.columns(4)
    with col_hr1:
        st.metric("Total Team Members", "48 Active", "All departments")
    with col_hr2:
        st.metric("Overall Team Morale", "78 / 100", "+2.1% (Healthy)")
    with col_hr3:
        st.metric("Stress Alerts (Active)", "3 Warnings", "-1 resolved this week", delta_color="inverse")
    with col_hr4:
        st.metric("Workplace Engagement", "92%", "Optimal")
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    col_gr1, col_gr2 = st.columns(2)
    
    with col_gr1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<p class="subsection-header">🏢 Morale Score Breakdown by Department</p>', unsafe_allow_html=True)
        
        dept_data = pd.DataFrame({
            "Department": ["Engineering", "Product Dev", "Sales & Marketing", "Customer Success", "HR & Admin"],
            "Average Morale": [72, 85, 78, 64, 88],
            "Average Stress Level": [62, 35, 45, 70, 20]
        })
        
        fig_dept = go.Figure()
        fig_dept.add_trace(go.Bar(x=dept_data["Department"], y=dept_data["Average Morale"], name="Average Morale (0-100)", marker_color="#a855f7"))
        fig_dept.add_trace(go.Bar(x=dept_data["Department"], y=dept_data["Average Stress Level"], name="Average Stress Index (0-100)", marker_color="#3b82f6"))
        fig_dept.update_layout(template="plotly_dark", barmode="group", height=300, margin=dict(t=30, b=20, l=10, r=10))
        st.plotly_chart(fig_dept, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_gr2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<p class="subsection-header">🌟 Overall Team Morale Distribution</p>', unsafe_allow_html=True)
        
        distribution_data = pd.DataFrame({
            "Status": ["Highly Motivated", "Balanced / Focused", "Neutral / Routine", "Slightly Stressed", "Severe Burnout Risk"],
            "Count": [15, 20, 8, 4, 1]
        })
        
        fig_pie = px.pie(distribution_data, values="Count", names="Status", color_discrete_sequence=px.colors.sequential.Purples_r)
        fig_pie.update_layout(template="plotly_dark", height=300, margin=dict(t=30, b=20, l=10, r=10))
        st.plotly_chart(fig_pie, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
    # --- STRESS MANAGEMENT ALERTS ENGINE (FEATURE 4) ---
    st.markdown('<p class="section-header">⚠️ Stress Management & Burnout Risk Alerts</p>', unsafe_allow_html=True)
    st.write("Amdox automatically scans rolling well-being scores to identify employees showing symptoms of prolonged burnout, enabling proactive HR outreach.")
    
    col_al1, col_al2 = st.columns([2, 1])
    
    with col_al1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<p class="subsection-header">Active Burnout Warnings</p>', unsafe_allow_html=True)
        
        st.error("""
        🚨 **Alert Reference: CS-8891 (Customer Success Dept)**
        * **Trigger Time**: May 19 (Today)
        * **Issue**: Well-being index dropped below **45** for 5 consecutive days. Voice analysis indicates high voice pitch variance & slow speech speed.
        * **Action Recommended**: Offer 1-day wellness leave or suggest temporary workload reassignment.
        """)
        
        st.warning("""
        ⚠️ **Alert Reference: ENG-1049 (Engineering Dept)**
        * **Trigger Time**: May 18 (Yesterday)
        * **Issue**: Visual analysis indicates elevated eye-blink strain ratios and slumped posture for 3 consecutive days. Text reflections report high frustration.
        * **Action Recommended**: HR sync meeting and automated recommendation of lower cognitive backlog tasks.
        """)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_al2:
        st.markdown('<div class="glass-card" style="height: 100%;">', unsafe_allow_html=True)
        st.markdown('<p class="subsection-header">Action Portal</p>', unsafe_allow_html=True)
        st.write("Initiate supportive, anonymized interventions:")
        
        if st.button("Schedule Wellness Day for CS-8891"):
            st.success("Notification sent! CS-8891 offered 1-day wellness pass.")
            
        if st.button("Adjust Workload for ENG-1049"):
            st.success("Workload adjustment approved. Assigned low cognitive backup backlog tasks.")
            
        if st.button("Trigger Global Meditation Sync"):
            st.success("Sent notification to all departments: 'Take a 5-minute collective breathing reset.'")
        st.markdown('</div>', unsafe_allow_html=True)

# ----------------- PORTAL 3: PRIVACY CENTER -----------------
elif app_mode == "🛡️ Privacy Center":
    
    st.markdown('<p class="section-header">🛡️ Enterprise Data Privacy & Trust Portal</p>', unsafe_allow_html=True)
    st.write("We build the core of Amdox on employee trust. Individual emotion metrics are completely sanitized, securely processed, and anonymized before aggregate managers ever see it.")
    
    col_pr1, col_pr2 = st.columns(2)
    
    with col_pr1:
        st.markdown('<div class="glass-card" style="height: 100%;">', unsafe_allow_html=True)
        st.markdown('<p class="subsection-header">🔐 Privacy Configuration Controls</p>', unsafe_allow_html=True)
        
        anonymize_name = st.toggle("Enable Anonymization (HR only sees system reference codes like ENG-1049)", value=True)
        encrypt_audio = st.toggle("Encrypt Vocal & Speech recordings immediately at rest (AES-256)", value=True)
        facial_posture = st.toggle("Facial Contour Posture: Do not store video streams; store only the coordinate vectors", value=True)
        gdpr_consent = st.checkbox("Employee has active control and consent to opt-out of multi-modal features at any time", value=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Apply Privacy Configurations"):
            st.success("Security configuration applied! System restarted token sanitizers.")
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_pr2:
        st.markdown('<div class="glass-card" style="height: 100%;">', unsafe_allow_html=True)
        st.markdown('<p class="subsection-header">📜 Compliance & Privacy Audit Checklist</p>', unsafe_allow_html=True)
        
        st.write("Current compliance status checklist:")
        st.markdown("""
        * **SOC 2 Type II Certified** - *PASSED*
        * **GDPR Article 25 (Privacy by Design)** - *COMPLIANT*
        * **HIPAA Mental Health Data Protocols** - *COMPLIANT*
        * **CCPA Data Opt-Out Integration** - *COMPLIANT*
        """)
        
        # Download button for simulated logs
        anonymized_log = mock_history_df.copy()
        anonymized_log["User_ID"] = "ANON-EMPLOYEE-A89"
        anonymized_csv = anonymized_log.to_csv(index=False).encode('utf-8')
        
        st.download_button(
            "Download Anonymized Employee Trend Logs (CSV)",
            data=anonymized_csv,
            file_name="anonymized_amdox_logs.csv",
            mime="text/csv"
        )
        st.markdown('</div>', unsafe_allow_html=True)

# ----------------- FOOTER -----------------
st.markdown("""
<div class="footer-text">
    <p>Amdox AI-Powered Task Optimizer &copy; 2026. Empathy and productivity synchronized.</p>
    <p>Support & Privacy inquiries: <a href="mailto:support@amdox.in" style="color: #a855f7; text-decoration: none;">support@amdox.in</a></p>
</div>
""", unsafe_allow_html=True)
