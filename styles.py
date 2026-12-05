"""
config/styles.py
123new
"""
import streamlit as st


def apply_styles() -> None:
    st.markdown(r"""
<style>
:root{
  --bg:#030711;--bg-2:#050a14;--panel:#07111f;--panel-2:#0d1728;
  --primary:#4F7CFF;--secondary:#7C3AED;--success:#00D17A;--warn:#FFB020;--danger:#FF6B6B;
  --text:#F8FAFC;--subtext:#8FA3BA;--border:rgba(255,255,255,.08);
}
header, [data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"], footer, #MainMenu {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
}
header {background:transparent !important;}
[data-testid="stHeader"]{background:transparent !important;border-bottom:1px solid rgba(255,255,255,.05) !important;}
[data-testid="stToolbar"]{right:1rem !important;}
[data-testid="stDecoration"]{display:none !important;}
#MainMenu{visibility:hidden !important;}
footer{visibility:hidden !important;}
html,body,#root,div[role="main"],.stApp,.block-container{
  background:linear-gradient(135deg,var(--bg),var(--bg-2)) !important;
  color:var(--text) !important;
}
.stApp,.block-container{padding:16px 22px 28px 22px !important;}

.ai-animated-bg{position:fixed;left:0;top:0;width:100%;height:100%;z-index:0;pointer-events:none;overflow:hidden}
.ai-animated-bg .glow{position:absolute;border-radius:50%;filter:blur(90px);opacity:0.35;animation:floatGlow 14s linear infinite}
.ai-animated-bg .g1{width:520px;height:520px;left:-140px;top:-140px;background:radial-gradient(circle at 30% 30%, rgba(79,124,255,0.9), transparent 35%)}
.ai-animated-bg .g2{width:440px;height:440px;right:-120px;bottom:-120px;background:radial-gradient(circle at 70% 70%, rgba(124,58,237,0.85), transparent 35%);animation-duration:16s}
.ai-animated-bg .g3{width:280px;height:280px;left:40%;top:20%;background:radial-gradient(circle at 50% 50%, rgba(0,209,122,0.75), transparent 40%);animation-duration:18s}
@keyframes floatGlow{0%{transform:translateY(0) scale(1)}50%{transform:translateY(-20px) scale(1.04)}100%{transform:translateY(0) scale(1)}}

.glass-card{background:linear-gradient(180deg, rgba(255,255,255,0.035), rgba(255,255,255,0.01));border:1px solid var(--border);backdrop-filter:blur(12px) saturate(120%);border-radius:16px;padding:16px;color:var(--text);box-shadow:0 10px 32px rgba(2,6,23,0.65);}
.hero-card{display:flex;gap:16px;align-items:center;padding:18px 20px;border-radius:18px;margin-bottom:16px;background:linear-gradient(115deg, rgba(79,124,255,0.12), rgba(124,58,237,0.08));border:1px solid rgba(255,255,255,0.08)}
.hero-title{font-size:20px;font-weight:800;color:var(--text);margin:0}
.hero-sub{color:var(--subtext);margin-top:4px;font-size:13px}
.hero-cta{background:linear-gradient(90deg,var(--primary),var(--secondary));padding:10px 14px;border-radius:12px;color:#fff;font-weight:800;box-shadow:0 8px 24px rgba(79,124,255,0.18)}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #050816 0%,
        #0a1022 100%
    );
}

[data-testid="stMetricValue"] {
    color: #67e8f9 !important;
}

.stButton > button {
    border-radius: 12px;
    border: 1px solid #22d3ee;
    background: #111827;
    color: white;
}

.stButton > button:hover {
    border-color: #c084fc;
    box-shadow: 0 0 12px #c084fc;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #0f172a;
}

/* Text */

section[data-testid="stSidebar"] {
    font-size: 12px;
}

/* File uploader */

[data-testid="stFileUploader"] {
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 4px;
}

                

/* Buttons */

.stButton > button {
    height: 32px;
    font-size: 12px;
    border-radius: 8px;
    border: 1px solid #334155;
    background: #111827;
    color: white;
}

.stButton > button:hover {
    border-color: #60a5fa;
}

/* Progress */

.stProgress > div > div {
    background: #3b82f6;
}

/* ======================================
   SIDEBAR TEXT VISIBILITY
====================================== */

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

/* captions */
[data-testid="stSidebar"] .stCaption {
    color: #cbd5e1 !important;
}

/* markdown text */
[data-testid="stSidebar"] p {
    color: #ffffff !important;
}

/* labels */
[data-testid="stSidebar"] label {
    color: #ffffff !important;
}

/* section headings */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] h4 {
    color: #ffffff !important;
}

/* buttons */
[data-testid="stSidebar"] .stButton button {
    color: white !important;
}

/* progress text */
[data-testid="stSidebar"] .stProgress {
    color: white !important;
}
/* =====================================
   AI COMMAND CENTER SIDEBAR
===================================== */

.ai-loader{

    position:fixed;

    top:50%;
    left:50%;

    transform:
        translate(-50%,-50%);

    z-index:99999;

    width:420px;

    padding:24px;

    border-radius:18px;

    background:
        linear-gradient(
            180deg,
            rgba(10,15,30,.98),
            rgba(18,25,45,.98)
        );

    border:
        1px solid rgba(79,124,255,.25);

    backdrop-filter:
        blur(16px);

    box-shadow:
        0 0 40px rgba(79,124,255,.20);

    text-align:center;
}

.ai-loader-title{

    color:#fbbf24;

    font-size:12px;

    letter-spacing:2px;

    font-weight:700;

    margin-bottom:14px;
}

.ai-loader-main{

    color:white;

    font-size:20px;

    font-weight:700;
}

.ai-loader-sub{

    color:#94a3b8;

    margin-top:8px;
}

.loader-dots{

    margin-top:16px;
}

.loader-dots span{

    width:8px;
    height:8px;

    display:inline-block;

    margin:0 4px;

    border-radius:50%;

    background:#4f7cff;

    animation:
      pulseDots 1.4s infinite;
}

.loader-dots span:nth-child(2){
    animation-delay:.2s;
}

.loader-dots span:nth-child(3){
    animation-delay:.4s;
}

@keyframes pulseDots{

  0%,80%,100%{
     transform:scale(0.8);
     opacity:.4;
  }

  40%{
     transform:scale(1.4);
     opacity:1;
  }
}                
                
.sb-title{
    color:#fbbf24;
    font-size:11px;
    font-weight:800;
    letter-spacing:1.5px;

    text-shadow:
        0 0 5px rgba(251,191,36,.8),
        0 0 10px rgba(251,191,36,.5),
        0 0 20px rgba(251,191,36,.2);

    padding-bottom:4px;

    border-bottom:
        1px solid rgba(251,191,36,.15);

}

.active-status{
23
color:#22c55e;
24
text-shadow:0 0 8px rgba(34,197,94,.35);
25
}
26
 
27
.pending-status{
28
color:#ef4444;
29
text-shadow:0 0 8px rgba(239,68,68,.35);
30
}
31
 
32
.loaded-status{
33
color:#facc15;
34
text-shadow:0 0 8px rgba(250,204,21,.35);
35
}
36
 
37
.metric-status{
38
color:#38bdf8;
39
text-shadow:0 0 8px rgba(56,189,248,.25);
40
}

.sb-row{
    display:flex;
    justify-content:space-between;
    align-items:center;
    padding:6px 0;
}

.sb-label{
    color:#94a3b8;
    font-size:13px;
}

.sb-value{
    font-size:14px;
    font-weight:700;
}

/* Sidebar */

[data-testid="stSidebar"]{
    background:#030711 !important;
}

/* Remove white boxes */

[data-testid="stSidebar"] div[data-testid="stMarkdownContainer"]{
    background:transparent !important;
}

/* Buttons */

[data-testid="stSidebar"] .stButton button{

    background:#111827 !important;

    border:1px solid #1e293b !important;

    color:white !important;

    border-radius:10px !important;

    font-size:11px !important;

    font-weight:700 !important;

    height:34px !important;

    min-height:34px !important;

    box-shadow:none !important;
}

[data-testid="stSidebar"] .stButton button:hover{

    border-color:#4f7cff !important;

    background:#172033 !important;

    color:white !important;
}

/* Plus button */

[data-testid="stSidebar"] button{
    color:white !important;
}

/* Progress */

[data-testid="stSidebar"] .stProgress > div > div{

    background:linear-gradient(
        90deg,
        #3b82f6,
        #7c3aed
    ) !important;
}

/* ====================================================
   Workspace Header
==================================================== */

.workspace-header{

    margin-top:-10px;
    margin-bottom:10px;

    padding:8px 12px;

    border-radius:12px;

    background:
        linear-gradient(
            90deg,
            rgba(79,124,255,.06),
            rgba(124,58,237,.04)
        );

    border:1px solid rgba(255,255,255,.06);

    position:relative;

    overflow:hidden;
}

/* blue glow line */

.workspace-header:before{

    content:"";

    position:absolute;

    left:0;
    top:0;

    width:100%;
    height:2px;

    background:
        linear-gradient(
            90deg,
            #4f7cff,
            #7c3aed,
            #4f7cff
        );

    box-shadow:
        0 0 12px rgba(79,124,255,.5);
}

/* project name */

.workspace-name{

    font-size:11px;

    letter-spacing:2px;

    font-weight:800;

    color:#fbbf24;

    text-transform:uppercase;

    text-shadow:
        0 0 8px rgba(251,191,36,.35);
}

/* tagline */

.workspace-tagline{

    margin-top:3px;

    font-size:24px;

    font-weight:700;

    color:#e2e8f0;

    line-height:1.2;
}                

/* ==========================================
   RADIO BUTTONS / SEGMENT CONTROL
========================================== */

div[role="radiogroup"]{
    gap:8px !important;
}

/* option container */

div[role="radiogroup"] label{

    background:#111827 !important;

    border:1px solid rgba(79,124,255,.15) !important;

    border-radius:10px !important;

    padding:6px 12px !important;

    color:#fde68a !important;

    transition:all .2s ease;
}

/* hover */

div[role="radiogroup"] label:hover{

    border-color:#4f7cff !important;

    box-shadow:
        0 0 12px rgba(79,124,255,.20);
}

/* selected */

div[role="radiogroup"] label:has(input:checked){

    background:
        linear-gradient(
            90deg,
            rgba(79,124,255,.20),
            rgba(124,58,237,.20)
        ) !important;

    border:1px solid #4f7cff !important;

    color:white !important;

    box-shadow:
        0 0 16px rgba(79,124,255,.25);
}

/* radio circle */

div[role="radiogroup"] input{
    accent-color:#4f7cff !important;
}
                                         
[data-testid="stSidebar"]{background:linear-gradient(180deg,#030711,#060b16) !important;padding:12px 10px 14px 10px !important;border-right:1px solid rgba(255,255,255,0.06);box-shadow:inset 0 1px 0 rgba(255,255,255,0.03),0 0 0 1px rgba(79,124,255,0.06)}
section[data-testid="stSidebar"]{background:linear-gradient(180deg,#030711,#060b16) !important;}
.sidebar-shell{display:flex;flex-direction:column;gap:10px}
.sidebar-hero{padding:12px 12px 10px 12px;border-radius:16px;background:linear-gradient(135deg, rgba(79,124,255,0.16), rgba(124,58,237,0.10));border:1px solid rgba(255,255,255,0.08);box-shadow:0 10px 26px rgba(79,124,255,0.06)}
.sidebar-title{font-size:16px;font-weight:800;color:#fff}
.sidebar-subtitle{font-size:11px;color:var(--subtext);margin-top:2px}
.sidebar-card{padding:10px 10px 11px 10px;border-radius:14px;background:linear-gradient(180deg, rgba(255,255,255,0.03), rgba(255,255,255,0.015));border:1px solid rgba(255,255,255,0.07);box-shadow:0 6px 18px rgba(2,6,23,0.35)}
.sidebar-pill{display:inline-block;padding:6px 8px;border-radius:999px;background:rgba(255,255,255,0.04);color:#dce7ff;font-size:10px;font-weight:800;margin:2px 0;letter-spacing:.2px;border:1px solid rgba(255,255,255,0.05)}
.sidebar-mini{padding:8px;border-radius:10px;background:rgba(255,255,255,0.02);border:1px solid rgba(255,255,255,0.04)}
.small-badge{display:inline-block;padding:6px 8px;border-radius:999px;background:linear-gradient(90deg, rgba(79,124,255,0.12), rgba(124,58,237,0.10));color:#e5edff;font-weight:800;font-size:10px;box-shadow:0 6px 14px rgba(79,124,255,0.05)}
.stat-row{display:flex;gap:8px;flex-wrap:wrap;margin-top:6px}
.stat-card{flex:1;min-width:110px;padding:8px 8px 9px 8px;border-radius:10px;background:rgba(255,255,255,0.025);border:1px solid rgba(255,255,255,0.05);text-align:center}
.stat-card .sv{font-size:16px;font-weight:800;color:var(--primary)}
.stat-card .sl{font-size:10px;color:var(--subtext);text-transform:uppercase;margin-top:2px}

.status-card{background:#111827;color:#67e8f9;border:1px solid rgba(255,255,255,0.12);border-radius:16px;padding:16px;margin-bottom:18px;box-shadow:0 20px 40px rgba(0,0,0,0.18)}
.status-card .status-title{font-size:13px;font-weight:800;color:var(--primary);margin-bottom:8px}
.status-card .status-meta{font-size:12px;color:var(--subtext);line-height:1.5}
.status-card code{background:rgba(255,255,255,0.05);padding:2px 6px;border-radius:6px;color:var(--text);}

.stTabs [role="tablist"] button{background:transparent;border:1px solid transparent;padding:8px 12px;border-radius:999px;margin-right:6px;color:var(--subtext);font-weight:700}
.stTabs [role="tablist"] button[aria-selected="true"]{background:linear-gradient(90deg,var(--primary),var(--secondary));color:#fff;box-shadow:0 8px 20px rgba(79,124,255,0.16)}
.stTabs [role="tablist"] button:hover{transform:translateY(-2px);transition:all .18s}

[data-testid="stSidebar"] div[data-testid="stButton"]>button{background:linear-gradient(90deg,var(--primary),var(--secondary)) !important;border:none !important;color:#fff !important;padding:8px 10px !important;border-radius:10px !important;font-weight:800 !important;box-shadow:0 8px 22px rgba(79,124,255,0.16) !important}
[data-testid="stSidebar"] div[data-testid="stButton"]>button:hover{transform:translateY(-2px) !important}div[data-testid="stButton"]>button{background:linear-gradient(90deg,var(--primary),var(--secondary)) !important;border:none !important;color:#fff !important;border-radius:10px !important;font-weight:800 !important;box-shadow:0 8px 22px rgba(79,124,255,0.16) !important;}
div[data-testid="stFileUploader"]{background:linear-gradient(180deg, rgba(12,18,33,0.98), rgba(20,26,45,0.98)) !important;border:1px solid rgba(255,255,255,0.08) !important;border-radius:16px !important;padding:10px !important;box-shadow:inset 0 1px 0 rgba(255,255,255,0.04) !important;}
div[data-testid="stFileUploader"] section,div[data-testid="stFileUploader"] > div{background:rgba(10,14,26,0.95) !important;border:1px solid rgba(255,255,255,0.05) !important;border-radius:12px !important;}
div[data-testid="stFileUploader"] button,div[data-testid="stFileUploader"] [data-testid="stBaseButton-secondary"]{background:rgba(93,130,255,0.22) !important;color:#eef2ff !important;border:1px solid rgba(93,130,255,0.30) !important;box-shadow:none !important;}
div[data-testid="stFileUploader"] button:hover{background:rgba(93,130,255,0.30) !important;}
div[data-testid="stFileUploader"] *{background:transparent !important;color:var(--text) !important;border-color:rgba(255,255,255,0.08) !important;}
div[data-testid="stFileUploader"] input,div[data-testid="stFileUploader"] label,div[data-testid="stFileUploader"] button{color:var(--text) !important;}

div[data-testid="stDataFrame"] div[role="grid"],div[data-testid="stDataFrame"] div[role="grid"] *{background:#030711 !important;color:#f8fafc !important;border-color:rgba(255,255,255,0.05) !important;}
div[data-testid="stDataFrame"] div[role="row"],div[data-testid="stDataFrame"] div[role="row"] > div,div[data-testid="stDataFrame"] div[role="gridcell"],div[data-testid="stDataFrame"] div[role="columnheader"]{background:#030711 !important;color:#f8fafc !important;border-color:rgba(255,255,255,0.05) !important;}
div[data-testid="stDataFrame"] div.stDataFrame,div[data-testid="stDataFrame"] div.stDataFrame > div{background:#030711 !important;}
div[data-testid="stTextInput"] input,div[data-testid="stTextArea"] textarea,div[data-testid="stSelectbox"] select,div[data-testid="stMultiselect"] div,div[data-testid="stSlider"] div{background:rgba(5,9,18,0.95) !important;border:1px solid rgba(255,255,255,0.08) !important;border-radius:10px !important;padding:10px !important;color:var(--primary) !important;}
div[data-testid="stTextInput"] input::placeholder,div[data-testid="stTextArea"] textarea::placeholder{color:rgba(111,167,255,0.6) !important;}
div[data-testid="stTextInput"] input,div[data-testid="stTextArea"] textarea{box-shadow:inset 0 0 0 1px rgba(255,255,255,0.06) !important;}
div[data-testid="stDataFrame"]{background:transparent !important;}
div[data-testid="stDataFrame"] table{background:#030711 !important;color:#f8fafc !important;}
div[data-testid="stDataFrame"] th,div[data-testid="stDataFrame"] td{background:#030711 !important;color:#f8fafc !important;border-color:rgba(255,255,255,0.05) !important;}
div[data-testid="stDataFrame"] thead th{background:#050a14 !important;color:#fff !important;border-bottom:1px solid rgba(255,255,255,0.08) !important;}
div[data-testid="stDataFrame"] tbody td{background:#030711 !important;color:#f8fafc !important;border-color:rgba(255,255,255,0.05) !important;}
.kpi-row{display:flex;gap:16px;margin-bottom:18px;flex-wrap:wrap}
.kpi-card{flex:1;min-width:160px;background:linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));border:1px solid var(--border);border-radius:12px;padding:16px}
.kpi-card .kv{font-size:22px;font-weight:800;color:var(--primary)}
.kpi-card .kl{font-size:12px;color:var(--subtext);text-transform:uppercase}
.sql-strip{display:flex;align-items:center;gap:10px;background:linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.008));border-radius:10px;padding:8px;border:1px solid var(--border)}
.sql-strip .badge{background:rgba(79,124,255,0.12);color:var(--primary);padding:6px 8px;border-radius:6px;font-weight:800}
.code-card{font-family:SFMono-Regular,Menlo,monospace;background:rgba(0,0,0,0.35);padding:12px;border-radius:8px;border:1px solid rgba(255,255,255,0.04)}
.exec-box{background:linear-gradient(90deg, rgba(79,124,255,0.08), rgba(124,58,237,0.04));border-left:3px solid var(--primary);border-radius:10px;padding:12px;color:var(--text)}
.dq-badge-green{background:rgba(0,209,122,0.08);color:var(--success);padding:6px 8px;border-radius:8px;font-weight:700}
.dq-badge-amber{background:rgba(255,176,32,0.06);color:var(--warn);padding:6px 8px;border-radius:8px;font-weight:700}
.dq-badge-red{background:rgba(255,107,107,0.06);color:var(--danger);padding:6px 8px;border-radius:8px;font-weight:700}
</style>
<div class="ai-animated-bg"><div class="glow g1"></div><div class="glow g2"></div><div class="glow g3"></div></div>
""", unsafe_allow_html=True)
