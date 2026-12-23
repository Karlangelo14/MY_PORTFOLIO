import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Karl Angelo Campilan | Portfolio",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- Portfolio details: edit these values when updating your website ---
NAME = "Karl Angelo Campilan"
EMAIL = "campilankarlangelo@gmail.com"
FACEBOOK_URL = "https://www.facebook.com/profile.php?id=61597608840400"
SERVICES = [
    ("Logos", "A clear, memorable mark that fits your brand and works at any size."),
    ("Posters", "Eye-catching layouts for events, promos and campaigns."),
    ("Product Packaging", "Labels and box designs that help your products stand out."),
    ("Film Editing", "Cuts, color, sound and titles that tell your story well."),
]
SKILLS = ["Photoshop", "Illustrator", "CapCut", "Figma"]

# Add your real work to the assets/projects folder and update this list.
PROJECTS = [
    {"title": "Logo project", "type": "Logos", "file": ""},
    {"title": "Poster project", "type": "Posters", "file": ""},
    {"title": "Packaging project", "type": "Product Packaging", "file": ""},
    {"title": "Video project", "type": "Film Editing", "file": ""},
]

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Roboto+Condensed:wght@400;700&display=swap');
:root { --orange:#ff7a00; --dark:#11110f; --panel:#1a1a18; }
.stApp { background:var(--dark); color:#fff; }
.block-container { max-width:1200px; padding-top:1.2rem; padding-bottom:2rem; }
html { scroll-behavior:smooth; }
h1,h2,h3,.brand { font-family:'Roboto Condensed',Arial,sans-serif !important; }
h1 { font-size:clamp(2.7rem,7vw,6rem) !important; line-height:1.02 !important; }
h2 { font-size:clamp(2rem,4.5vw,4rem) !important; margin-bottom:1rem !important; }
p { line-height:1.55; }
a { color:var(--orange) !important; }
.hero { padding:5rem 0 3rem; }
.hero-kicker { color:var(--orange); font-weight:700; letter-spacing:.18em; text-transform:uppercase; }
.hero-sub { font-size:1.35rem; color:#d2d2d2; }
.orange { color:var(--orange); }
.service-card { background:var(--panel); border-top:5px solid var(--orange); padding:1.4rem; min-height:175px; border-radius:3px; }
.service-card h3 { margin-top:0; }
.service-card p { color:#bdbdbd; }
.skill { background:var(--orange); color:white; border-radius:30px; padding:.65rem 1rem; text-align:center; font-weight:700; }
.section { padding:3.3rem 0; }
.light { background:#fff; color:#111; padding:3rem 2rem; border-radius:4px; }
.project-card { background:var(--panel); border-top:4px solid var(--orange); padding:1rem; border-radius:3px; height:100%; }
.project-placeholder { height:150px; display:flex; align-items:center; justify-content:center; color:#aaa; background:#252522; }
footer { color:var(--orange); text-align:center; padding:2rem 0 1rem; }
div[data-testid="stHorizontalBlock"] { gap:1rem; }
.stButton > button { border-radius:30px; border:1px solid var(--orange); }
.stButton > button[kind="primary"] { background:var(--orange); color:white; border:0; }
@media(max-width:700px) { .hero {padding:2rem 0;} .light {padding:1.5rem 1rem;} }
</style>
""", unsafe_allow_html=True)

# Navigation
st.markdown("""
<div style="background:#1a1a18;padding:14px 22px;border-radius:40px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;">
 <strong class="brand" style="font-size:1.5rem;">KCA</strong>
 <span style="color:#eee;">Home　　Services　　About Me　　Projects</span>
 <a href="#contact" style="background:#ff7a00;color:white!important;padding:9px 20px;border-radius:30px;font-weight:bold;">Contact Me</a>
</div>
""", unsafe_allow_html=True)

# Hero
left, right = st.columns([1.2, 0.8], vertical_alignment="center")
with left:
    st.markdown('<div class="hero"><div class="hero-kicker">Hello!</div>', unsafe_allow_html=True)
    st.markdown(f"# I’m {NAME}")
    st.markdown('<div class="hero-sub"><span class="orange">Graphics Designer</span> &amp; Video Editor</div></div>', unsafe_allow_html=True)
    st.markdown(f'<a href="mailto:{EMAIL}" style="display:inline-block;background:#ff7a00;color:white!important;padding:12px 28px;border-radius:30px;font-weight:bold;margin:12px 8px 0 0;">Hire Me</a><a href="{FACEBOOK_URL}" target="_blank" style="display:inline-block;border:1px solid #ff7a00;padding:12px 24px;border-radius:30px;margin-top:12px;">Facebook Page</a>', unsafe_allow_html=True)
with right:
    hero_path = Path("assets/hero.jpg")
    if hero_path.exists():
        st.image(str(hero_path), use_container_width=True)

st.markdown('<div style="background:#ff7a00;color:white;padding:16px 10px;text-align:center;font-size:1.15rem;font-weight:700;letter-spacing:.04em;">LOGOS　 ★　 POSTERS　 ★　 PRODUCT PACKAGING　 ★　 FILM EDITING</div>', unsafe_allow_html=True)

# Services
st.markdown('<div class="section" id="services"></div>', unsafe_allow_html=True)
st.header("Services")
cols = st.columns(4)
for col, (title, description) in zip(cols, SERVICES):
    with col:
        st.markdown(f'<div class="service-card"><h3>{title}</h3><p>{description}</p></div>', unsafe_allow_html=True)

# About and skills
st.markdown('<div class="section" id="about"></div>', unsafe_allow_html=True)
st.markdown('<div class="light">', unsafe_allow_html=True)
st.header("About Me")
st.write(f"I’m {NAME}, a graphics designer and video editor. I help people and businesses present their ideas through clean design and engaging video.")
st.subheader("Skills & Tools")
skill_cols = st.columns(4)
for col, skill in zip(skill_cols, SKILLS):
    with col:
        st.markdown(f'<div class="skill">{skill}</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# Projects
st.markdown('<div class="section" id="projects"></div>', unsafe_allow_html=True)
st.header("Projects")
categories = ["All", "Logos", "Posters", "Product Packaging", "Film Editing"]
selected = st.radio("Filter projects", categories, horizontal=True, label_visibility="collapsed")
visible_projects = [p for p in PROJECTS if selected == "All" or p["type"] == selected]
project_cols = st.columns(3)
for i, project in enumerate(visible_projects):
    with project_cols[i % 3]:
        st.markdown('<div class="project-card">', unsafe_allow_html=True)
        file_path = Path("assets/projects") / project["file"] if project["file"] else None
        if file_path and file_path.exists():
            if file_path.suffix.lower() in [".mp4", ".webm"]:
                st.video(str(file_path))
            else:
                st.image(str(file_path), use_container_width=True)
        else:
            st.markdown('<div class="project-placeholder">Project image/video goes here</div>', unsafe_allow_html=True)
        st.markdown(f'**{project["title"]}**<br><span style="color:#aaa;">{project["type"]}</span></div>', unsafe_allow_html=True)

# Contact
st.markdown('<div class="section" id="contact"></div>', unsafe_allow_html=True)
st.markdown('<div class="light">', unsafe_allow_html=True)
st.header("Contact Me")
st.write("Have a logo, poster, package or video in mind? Send me the details and your deadline below.")
st.markdown(f'<a href="mailto:{EMAIL}" style="display:inline-block;background:#ff7a00;color:white!important;padding:12px 24px;border-radius:30px;font-weight:bold;margin-right:10px;">Email {EMAIL}</a><a href="{FACEBOOK_URL}" target="_blank" style="display:inline-block;background:#ff7a00;color:white!important;padding:12px 24px;border-radius:30px;font-weight:bold;">Facebook Page</a>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<footer>© 2026 Karl Angelo Campilan</footer>', unsafe_allow_html=True)
