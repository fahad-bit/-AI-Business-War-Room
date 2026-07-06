"""
AI Business War Room v6 - Venture Capital Intelligence Simulator
Production-grade multi-agent VC analysis engine with strict hard rules,
explicit conflict detection, and risk-weighted decision making using glassmorphism UI.
"""
import streamlit as st
import json
from datetime import datetime
from utils.executor import ParallelExecutor
from utils.models import DecisionType

# Page config
st.set_page_config(
    page_title="AI Business War Room v6",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================================
# GLASSMORPHISM CSS THEME - Dark Mode with Neon Accents (v5)
# ============================================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Main background - dark gradient */
    .stApp {
        background: linear-gradient(135deg, #0f0f1e 0%, #1a1a3e 50%, #0f0f1e 100%);
        background-attachment: fixed;
    }
    
    /* Remove Streamlit defaults */
    .stApp > header {
        background: transparent;
        border: none;
    }
    
    /* Glass card base style */
    .glass-card {
        background: rgba(255, 255, 255, 0.05) !important;
        backdrop-filter: blur(10px) !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
        border-radius: 16px !important;
        padding: 24px !important;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1) !important;
        transition: all 0.3s ease !important;
    }
    
    .glass-card:hover {
        border: 1px solid rgba(100, 200, 255, 0.4) !important;
        box-shadow: 0 12px 48px rgba(100, 200, 255, 0.15) !important;
    }
    
    /* CEO Decision card - highlighted */
    .ceo-decision-card {
        background: rgba(0, 150, 255, 0.08) !important;
        backdrop-filter: blur(20px) !important;
        border: 2px solid rgba(0, 200, 255, 0.3) !important;
        border-radius: 20px !important;
        padding: 32px !important;
        box-shadow: 0 12px 48px rgba(0, 200, 255, 0.2) !important;
    }
    
    /* Conflict card - warning style */
    .conflict-card {
        background: rgba(255, 100, 100, 0.06) !important;
        backdrop-filter: blur(15px) !important;
        border: 1px solid rgba(255, 150, 150, 0.3) !important;
        border-radius: 12px !important;
        padding: 16px !important;
        margin: 8px 0 !important;
    }
    
    /* Agent score cards */
    .agent-score-card {
        background: rgba(255, 255, 255, 0.07) !important;
        backdrop-filter: blur(15px) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 16px !important;
        padding: 20px !important;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .agent-score-card:hover {
        background: rgba(100, 200, 255, 0.12) !important;
        border: 1px solid rgba(100, 200, 255, 0.4) !important;
        transform: translateY(-4px);
    }
    
    /* Neon accent colors */
    .neon-cyan { color: #00d4ff; }
    .neon-green { color: #00ff88; }
    .neon-purple { color: #da70d6; }
    .neon-pink { color: #ff006e; }
    .neon-yellow { color: #ffb700; }
    
    /* Score colors */
    .score-9-10 { color: #00ff88; font-weight: 700; }
    .score-7-8 { color: #00d4ff; font-weight: 700; }
    .score-5-6 { color: #ffb700; font-weight: 700; }
    .score-0-4 { color: #ff006e; font-weight: 700; }
    
    /* Headings */
    h1 { background: linear-gradient(90deg, #00d4ff, #00ff88); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
    h2 { color: #00d4ff; }
    h3 { color: #ffffff; }
    
    /* Text styling */
    p { color: #e0e0e0; }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        padding: 10px 20px;
        background: rgba(100, 200, 255, 0.1);
        border-radius: 12px;
        border: 1px solid rgba(100, 200, 255, 0.2);
        color: #00d4ff;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background: rgba(0, 200, 255, 0.2) !important;
        border: 2px solid rgba(0, 200, 255, 0.5) !important;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(90deg, #00d4ff, #0099ff) !important;
        color: #000 !important;
        font-weight: 700 !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 12px 32px !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 24px rgba(0, 200, 255, 0.3) !important;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# PAGE HEADER
# ============================================================================

st.markdown("""
<div style='text-align: center; margin: 40px 0;'>
    <h1 style='font-size: 48px; margin: 0; letter-spacing: 2px;'>🚀 AI BUSINESS WAR ROOM</h1>
    <h3 style='color: #00d4ff; margin-top: 8px; font-weight: 300;'>v5 - Investor Grade Startup Simulator</h3>
    <p style='color: #888; font-size: 12px; margin-top: 16px;'>Advanced multi-agent analysis with conflict detection, risk penalties & VC-grade decision logic</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ============================================================================
# SIDEBAR - System Info
# ============================================================================

with st.sidebar:
    st.markdown("#### 🧠 **System Architecture**")
    st.markdown("""
    - 📍 **Market Agent**: Demand analysis (0.30)
    - 💰 **Finance Agent**: Profitability (0.40)
    - ⚠️ **Risk Agent**: Failure analysis (0.20)
    - 📢 **Marketing Agent**: Growth (0.10)
    - 🧠 **CEO Agent**: Final decision
    """)
    
    st.markdown("#### ⚙️ **Decision Logic**")
    st.markdown("""
    **(M×0.3) + (F×0.4) + ((10-R)×0.2) + (Mk×0.1)**
    
    **Risk Penalty**: R > 7 → -25%
    
    **Blocking Rules**:
    - NOT_VIABLE → NO
    - HIGH RISK + Weak Finance → MAYBE
    """)

# ============================================================================
# MAIN INPUT
# ============================================================================

st.markdown("### 📝 Enter Your Business Idea")
business_idea = st.text_area(
    "Your business concept:",
    placeholder="E.g., A blockchain-based platform for decentralized autonomous organizations with tokenized voting and smart contract automation...",
    height=120,
    label_visibility="collapsed"
)

col1, col2 = st.columns([4, 1])
with col2:
    run_button = st.button("🎯 Run Analysis", use_container_width=True, type="primary")

# ============================================================================
# ANALYSIS EXECUTION
# ============================================================================

if run_button and business_idea.strip():
    with st.spinner("🔍 AI agents analyzing market conditions..."):
        try:
            market, finance, risk, marketing, ceo_decision, elapsed = ParallelExecutor.run_all_agents(business_idea)
            
            st.success(f"✅ Analysis complete in **{elapsed:.2f}s**")
            
            # ================================================================
            # CEO DECISION - PROMINENT
            # ================================================================
            st.markdown("---")
            st.markdown("### 🧠 CEO FINAL DECISION")
            
            decision_emoji = {"YES": "✅", "NO": "❌", "MAYBE": "⚠️"}.get(ceo_decision.decision.value, "❓")
            
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.markdown(f"""
                <div class='glass-card' style='border: 2px solid rgba(0, 200, 255, 0.4); text-align: center; padding: 24px;'>
                    <div style='font-size: 48px; margin-bottom: 12px;'>{decision_emoji}</div>
                    <div style='font-size: 24px; font-weight: 700; color: #00d4ff;'>{ceo_decision.decision.value}</div>
                    <div style='font-size: 12px; color: #888; margin-top: 8px;'>Decision</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class='glass-card' style='text-align: center; padding: 24px;'>
                    <div style='font-size: 12px; color: #888; margin-bottom: 8px;'>Final Score</div>
                    <div style='font-size: 32px; font-weight: 700; color: #00d4ff;'>{ceo_decision.final_score}/10</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                conf_color = {"HIGH": "#00ff88", "MEDIUM": "#ffb700", "LOW": "#ff006e"}.get(ceo_decision.confidence_level, "#00d4ff")
                st.markdown(f"""
                <div class='glass-card' style='text-align: center; padding: 24px;'>
                    <div style='font-size: 12px; color: #888; margin-bottom: 8px;'>Confidence</div>
                    <div style='font-size: 20px; font-weight: 700; color: {conf_color};'>{ceo_decision.confidence_level}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col4:
                st.markdown(f"""
                <div class='glass-card' style='text-align: center; padding: 24px;'>
                    <div style='font-size: 12px; color: #888; margin-bottom: 8px;'>Duration</div>
                    <div style='font-size: 24px; font-weight: 700; color: #00ff88;'>{elapsed:.2f}s</div>
                </div>
                """, unsafe_allow_html=True)
            
            # Investment Recommendation
            st.markdown("#### Investment Thesis")
            st.markdown(f"> {ceo_decision.investment_recommendation}")
            
            st.markdown("#### CEO Analysis")
            st.markdown(ceo_decision.reasoning)
            
            # ================================================================
            # CONFLICTS
            # ================================================================
            conflict_count = len([c for c in ceo_decision.conflicts_found if "⚠️" in c])
            if conflict_count > 0:
                st.markdown("---")
                st.markdown(f"### ⚠️ CONFLICTS DETECTED ({conflict_count})")
                
                for conflict in ceo_decision.conflicts_found:
                    if "⚠️" in conflict:
                        st.markdown(f"""<div class='conflict-card'><strong>{conflict}</strong></div>""", unsafe_allow_html=True)
                
                st.markdown("#### Resolution")
                st.markdown(ceo_decision.conflict_resolution)
            
            # ================================================================
            # RED FLAGS
            # ================================================================
            if ceo_decision.red_flags:
                st.markdown("---")
                st.markdown("### 🚩 CRITICAL RED FLAGS")
                for flag in ceo_decision.red_flags:
                    st.markdown(f"• {flag}")
            
            # ================================================================
            # STRENGTHS & WEAKNESSES
            # ================================================================
            st.markdown("---")
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### ✅ Key Strengths")
                for s in ceo_decision.key_strengths:
                    st.markdown(f"• {s}")
            
            with col2:
                st.markdown("### ❌ Key Weaknesses")
                for w in ceo_decision.key_weaknesses:
                    st.markdown(f"• {w}")
            
            # ================================================================
            # AGENT SCORES
            # ================================================================
            st.markdown("---")
            st.markdown("### 📊 Agent Intelligence Scores")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown(f"""
                <div class='agent-score-card'>
                    <div style='font-size: 28px; margin-bottom: 8px;'>📍</div>
                    <div style='font-size: 16px; font-weight: 700; margin-bottom: 4px;'>Market</div>
                    <div style='font-size: 36px; font-weight: 700; color: #00d4ff;'>{market.score:.1f}</div>
                    <div style='font-size: 11px; color: #aaa; margin-top: 8px;'>{market.demand_level}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class='agent-score-card'>
                    <div style='font-size: 28px; margin-bottom: 8px;'>💰</div>
                    <div style='font-size: 16px; font-weight: 700; margin-bottom: 4px;'>Finance</div>
                    <div style='font-size: 36px; font-weight: 700; color: #00d4ff;'>{finance.score:.1f}</div>
                    <div style='font-size: 11px; color: #aaa; margin-top: 8px;'>{finance.financial_viability}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                <div class='agent-score-card'>
                    <div style='font-size: 28px; margin-bottom: 8px;'>⚠️</div>
                    <div style='font-size: 16px; font-weight: 700; margin-bottom: 4px;'>Risk</div>
                    <div style='font-size: 36px; font-weight: 700; color: #ff006e;'>{risk.score:.1f}</div>
                    <div style='font-size: 11px; color: #aaa; margin-top: 8px;'>{risk.risk_level}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col4:
                st.markdown(f"""
                <div class='agent-score-card'>
                    <div style='font-size: 28px; margin-bottom: 8px;'>📢</div>
                    <div style='font-size: 16px; font-weight: 700; margin-bottom: 4px;'>Marketing</div>
                    <div style='font-size: 36px; font-weight: 700; color: #00d4ff;'>{marketing.score:.1f}</div>
                    <div style='font-size: 11px; color: #aaa; margin-top: 8px;'>{marketing.growth_difficulty}</div>
                </div>
                """, unsafe_allow_html=True)
            
            # ================================================================
            # DETAILED ANALYSIS - TABS
            # ================================================================
            st.markdown("---")
            st.markdown("### 📋 Detailed Analysis")
            
            tab1, tab2, tab3, tab4, tab5 = st.tabs([
                "📍 Market", "💰 Finance", "⚠️ Risk", "📢 Marketing", "📊 Summary"
            ])
            
            with tab1:
                st.markdown(f"**Demand**: {market.demand_level}")
                st.markdown(f"**Size**: {market.market_size}")
                st.markdown(f"**Competition**: {market.competition_intensity}")
                st.markdown(f"**Audience**: {market.target_audience}")
                st.markdown(f"**Growth**: {market.growth_potential}")
                st.markdown(f"**Confidence**: {market.confidence_level}")
                if market.opportunities:
                    st.markdown("**Opportunities**:\n" + "\n".join([f"✓ {o}" for o in market.opportunities]))
                if market.market_risks:
                    st.markdown("**Risks**:\n" + "\n".join([f"✗ {r}" for r in market.market_risks]))
                if market.assumptions:
                    st.markdown("**Assumptions**:\n" + "\n".join([f"• {a}" for a in market.assumptions]))
            
            with tab2:
                st.markdown(f"**Verdict**: {finance.financial_viability}")
                st.markdown(f"**Startup Cost**: {finance.startup_cost}")
                st.markdown(f"**Monthly Burn**: {finance.monthly_burn_rate}")
                st.markdown(f"**Break-even**: {finance.break_even_months}")
                st.markdown(f"**P&L**: {finance.first_year_profit_loss}")
                st.markdown(f"**ROI**: {finance.roi_potential}")
                st.markdown(f"**Confidence**: {finance.confidence_level}")
                if finance.concerns:
                    st.markdown("**Concerns**:\n" + "\n".join([f"⚠️ {c}" for c in finance.concerns]))
                if finance.assumptions:
                    st.markdown("**Assumptions**:\n" + "\n".join([f"• {a}" for a in finance.assumptions]))
            
            with tab3:
                st.markdown(f"**Level**: {risk.risk_level}")
                st.markdown(f"**Failure**: {risk.failure_probability}")
                st.markdown(f"**Mitigation**: {risk.mitigation_difficulty}")
                st.markdown(f"**Worst Case**: {risk.worst_case_scenario}")
                st.markdown(f"**Confidence**: {risk.confidence_level}")
                if risk.major_risks:
                    st.markdown("**Risks**:\n" + "\n".join([f"• {r}" for r in risk.major_risks[:3]]))
                if risk.critical_challenges:
                    st.markdown("**Challenges**:\n" + "\n".join([f"• {c}" for c in risk.critical_challenges[:3]]))
            
            with tab4:
                st.markdown(f"**Growth Difficulty**: {marketing.growth_difficulty}")
                st.markdown(f"**Positioning**: {marketing.brand_positioning}")
                st.markdown(f"**Scalability**: {marketing.scalability_potential}")
                st.markdown(f"**CAC**: {marketing.customer_acquisition_cost}")
                st.markdown(f"**TTB**: {marketing.time_to_break_even}")
                st.markdown(f"**First Year**: {marketing.expected_first_year_customers}")
                if marketing.target_channels:
                    st.markdown("**Channels**:\n" + "\n".join([f"• {c}" for c in marketing.target_channels]))
                if marketing.assumptions:
                    st.markdown("**Assumptions**:\n" + "\n".join([f"• {a}" for a in marketing.assumptions]))
            
            with tab5:
                st.markdown("#### Risk vs Opportunity")
                st.markdown(ceo_decision.risk_vs_opportunity_balance)
                
                st.markdown("#### Next Steps")
                for i, step in enumerate(ceo_decision.next_steps, 1):
                    st.markdown(f"{i}. {step}")
                
                st.json({
                    "decision": ceo_decision.decision.value,
                    "final_score": ceo_decision.final_score,
                    "confidence": ceo_decision.confidence_level,
                    "conflicts": conflict_count,
                    "duration_seconds": elapsed
                })
        
        except Exception as e:
            st.error(f"❌ Failed: {str(e)}")

elif run_button:
    st.warning("⚠️ Enter a business idea first.")

st.divider()
st.markdown("""
<div style='text-align: center; color: #666; font-size: 12px; padding: 20px;'>
    🚀 AI Business War Room v5 • Groq API • Multi-Agent Analyzer
</div>
""", unsafe_allow_html=True)
