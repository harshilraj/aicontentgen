import streamlit as st
import os
import time

# --- PREMIUM DARK SaaS CONFIG ---
st.set_page_config(
    page_title="AI Content Engine | Premium",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- ADVANCED CSS INJECTION ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    /* Global Base */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        color: white;
    }

    /* Radial Gradient Background */
    .stApp {
        background: radial-gradient(circle at top, #1e3a8a 0%, #0b0f19 50%, #05070a 100%) !important;
        background-attachment: fixed !important;
    }

    /* Container Spacing */
    .block-container {
        padding-top: 5rem;
        max-width: 800px;
        margin: auto;
    }

    /* Typography & Gradients */
    .main-title {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(90deg, #60a5fa, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
        letter-spacing: -0.05em;
    }
    .sub-title {
        font-size: 1.1rem;
        color: #9ca3af;
        text-align: center;
        margin-bottom: 4rem;
        font-weight: 400;
    }

    /* Glassmorphism Cards */
    .glass-card {
        background: rgba(17, 24, 39, 0.7);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.8);
        animation: fadeIn 0.8s ease-out;
    }

    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* Input Upgrade */
    .stTextInput > div > div > input {
        background-color: #111827 !important;
        border: 1px solid #1f2937 !important;
        border-radius: 12px !important;
        color: white !important;
        padding: 14px 20px !important;
        font-size: 1rem !important;
        transition: all 0.3s !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1) !important;
    }
    .stTextInput > div > div > input:focus {
        border-color: #3b82f6 !important;
        box-shadow: 0 0 15px rgba(59, 130, 246, 0.4) !important;
    }

    /* Premium Button */
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #3b82f6, #8b5cf6) !important;
        color: white !important;
        border-radius: 12px !important;
        border: none !important;
        padding: 0.9rem 1.5rem !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.3) !important;
        margin-top: 1.5rem !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(59, 130, 246, 0.5) !important;
        filter: brightness(1.1);
    }
    .stButton > button:active {
        transform: translateY(0);
    }

    /* Badges */
    .badge {
        display: inline-flex;
        align-items: center;
        padding: 4px 12px;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 1.25rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    .badge-strategy { background: rgba(59, 130, 246, 0.15); color: #60a5fa; border-color: rgba(59, 130, 246, 0.3); }
    .badge-script { background: rgba(139, 92, 246, 0.15); color: #a78bfa; border-color: rgba(139, 92, 246, 0.3); }
    .badge-hooks { background: rgba(16, 185, 129, 0.15); color: #34d399; border-color: rgba(16, 185, 129, 0.3); }

    /* Section Title */
    .section-title {
        font-size: 1.4rem;
        font-weight: 700;
        color: #f3f4f6;
        margin-bottom: 1.5rem;
        display: flex;
        align-items: center;
        gap: 10px;
    }

    /* Hook Mini Card */
    .hook-mini-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 12px;
        padding: 18px;
        margin-bottom: 1rem;
        transition: all 0.3s;
    }
    .hook-mini-card:hover {
        border-color: rgba(96, 165, 250, 0.4);
        background: rgba(255, 255, 255, 0.05);
        transform: translateX(4px);
    }
    .hook-number {
        color: #60a5fa;
        font-weight: 800;
        margin-right: 12px;
    }
    .hook-txt {
        color: #e5e7eb;
        line-height: 1.5;
        font-weight: 500;
    }

    /* Progress Customization */
    .stStatus { background: rgba(17, 24, 39, 0.6) !important; border-radius: 12px !important; }

    /* Hide Defaults */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Code Block styling */
    .stCode {
        border-radius: 12px !important;
        background-color: #05070a !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
    }
</style>
""", unsafe_allow_html=True)

# --- APP LAYOUT ---
# Header
st.markdown('<div class="main-title">AI Content Engine</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">High-fidelity content strategy for elite creators. Powered by Advanced AI.</div>', unsafe_allow_html=True)

# Input Box
topic = st.text_input("Topic Input", placeholder="e.g. AI GTM strategy", label_visibility="collapsed")
generate_btn = st.button("Generate Content")

if generate_btn:
    if not topic:
        st.toast("Please specify a topic...", icon="💎")
    else:
        try:
            # Enhanced Status/Progress
            with st.status("💎 Architecting Viral Content...", expanded=True) as status:
                st.write("📡 Scraping high-impact cross-platform data...")
                from main import run_pipeline
                
                # Logic Execution
                results = run_pipeline(topic)
                
                if results["error"]:
                    status.update(label="System Error Encountered", state="error")
                    st.error(f"Fault in Pipeline: {results['error']}")
                else:
                    status.update(label="Asset Generation Complete", state="complete", expanded=False)
                    
                    # --- GLASS OUTPUT RENDERING ---
                    
                    # 1. Insights
                    st.markdown(f"""
                    <div class="glass-card">
                        <div class="badge badge-strategy">Strategic Analysis</div>
                        <div class="section-title">📊 Market Insights & Patterns</div>
                        <div style="color: #d1d5db; line-height: 1.7; font-size: 0.95rem;">
                            {results['validated_insight'].replace('Pattern', '<br><b style="color:#60a5fa;">Pattern</b>').replace('Best angle', '<br><br><b style="color:#60a5fa;">Best Angle</b>').replace('Why it works', '<br><b style="color:#60a5fa;">Why it works</b>')}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # 2. Script
                    st.markdown("""
                    <div class="glass-card">
                        <div class="badge badge-script">Master Script</div>
                        <div class="section-title">📝 Targeted Creator Script</div>
                    </div>
                    """, unsafe_allow_html=True)
                    st.code(results['script'], language="text")
                    
                    # 3. Hooks
                    st.markdown("""
                    <div class="glass-card">
                        <div class="badge badge-hooks">Viral Engagement</div>
                        <div class="section-title">🎯 Psychological Engagement Hooks</div>
                    """)
                    
                    # Parse and render hook mini-cards
                    hooks_raw = results['hooks'].split('\n\n')
                    for i, hook_block in enumerate(hooks_raw, 1):
                        lines = hook_block.split('\n')
                        if len(lines) >= 1:
                            # Clean up hook text
                            h_text = lines[0].strip()
                            # Strip leading numbers if present since we add our own
                            if h_text and h_text[0].isdigit() and (h_text[1] == '.' or h_text[1] == ')'):
                                h_text = h_text[2:].strip()
                            
                            st.markdown(f"""
                            <div class="hook-mini-card">
                                <span class="hook-number">{i}</span>
                                <span class="hook-txt">{h_text}</span>
                                <div style="margin-top: 8px; font-size: 0.8rem; color: #6b7280;">{" ".join(lines[1:])}</div>
                            </div>
                            """, unsafe_allow_html=True)
                    
                    st.markdown("</div>", unsafe_allow_html=True)
                    
                    # 4. Recommendation
                    st.markdown(f"""
                    <div class="glass-card" style="border-left: 5px solid #8b5cf6;">
                        <div class="badge badge-script" style="background: rgba(139, 92, 246, 0.25);">Expert Verdict</div>
                        <div class="section-title">⭐ Primary Selection</div>
                        <div style="color: #e5e7eb; font-size: 1rem;">{results['best_hook_why']}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Export Section
                    c1, c2 = st.columns(2)
                    with c1:
                        st.download_button("📥 Export Strategy (.md)", 
                                         f"# Content Report: {topic}\n\n" + results['validated_insight'] + "\n\n" + results['script'] + "\n\n" + results['hooks'],
                                         file_name=f"export_{topic.replace(' ', '_')}.md")
                    with c2:
                        if st.button("🔄 New Strategy"):
                            st.rerun()

        except Exception as e:
            st.error(f"Critical UX Fault: {str(e)}")
