import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import time

st.set_page_config(page_title="Interaktywny Mikołaj v2", page_icon="🎅", layout="centered")

st.title("🎅 Interaktywny Święty Mikołaj z efektami")
st.write("Dostosuj wygląd Mikołaja oraz otoczenia na żywo!")

# Dynamicznie padający śnieg Streamlit
st.snow()

# --- PANEL KONTROLNY ---
st.sidebar.header("Ustawienia Mikołaja")

# Wybór koloru ubrania
outfit_color = st.sidebar.color_picker("Kolor stroju Mikołaja", "#E74C3C")

# Suwaki do interakcji
body_size = st.sidebar.slider("Wielkość ciała", min_value=0.6, max_value=1.8, value=1.0, step=0.1)
beard_length = st.sidebar.slider("Długość brody", min_value=0.5, max_value=3.5, value=2.0, step=0.1)
bag_size = st.sidebar.slider("Wielkość worka z prezentami", min_value=0.5, max_value=2.5, value=1.0, step=0.1)

# Tworzenie rysunku matplotlib
fig, ax = plt.subplots(figsize=(8, 10), facecolor='#0B132B')
ax.set_facecolor('#0B132B')

# --- ŚNIEŻYNKI W TLE (Statyczne gwiazdy/płatki) ---
np.random.seed(42)
for _ in range(60):
    x = np.random.uniform(-4, 4)
    y = np.random.uniform(-6.0, 4.0)
    if not (abs(x) < 1.8 * body_size and y > -5.0 and y < 3.0):
        size = np.random.uniform(0.015, 0.06)
        alpha = np.random.uniform(0.4, 0.9)
        flake = patches.Circle((x, y), size, color='white', alpha=alpha, zorder=0)
        ax.add_patch(flake)

# --- WOREK Z PREZENTAMI ---
bag_width = 1.8 * bag_size
bag_height = 2.2 * bag_size
bag_x = -1.3 * body_size - (bag_size - 1.0) * 0.4
bag_y = -2.5 - (bag_size - 1.0) * 0.5

bag_body = patches.Ellipse((bag_x, bag_y), bag_width, bag_height, angle=20, color='#8B5A2B', zorder=1)
ax.add_patch(bag_body)

bag_tie = patches.Circle((bag_x + 0.6 * bag_size, bag_y + 0.9 * bag_size), 0.25 * bag_size, color='#CD853F', zorder=1.5)
ax.add_patch(bag_tie)

# --- NOGI I BUTY ---
leg_width = 0.4 * body_size
leg_height = 1.2
leg_l = patches.Rectangle((-0.6 * body_size, -4.8), leg_width, leg_height, color=outfit_color, zorder=1)
boot_l = patches.Ellipse((-0.4 * body_size, -4.8), 0.7 * body_size, 0.4, color='black', zorder=2)
ax.add_patch(leg_l)
ax.add_patch(boot_l)

leg_r = patches.Rectangle((0.2 * body_size, -4.8), leg_width, leg_height, color=outfit_color, zorder=1)
boot_r = patches.Ellipse((0.4 * body_size, -4.8), 0.7 * body_size, 0.4, color='black', zorder=2)
ax.add_patch(leg_r)
ax.add_patch(boot_r)

# --- BRZUCH (TUŁÓW - skalowany suwakiem) ---
torso_width = 2.6 * body_size
torso_height = 3.2 * body_size
torso_y = -2.3 * body_size
torso = patches.Ellipse((0, torso_y), torso_width, torso_height, color=outfit_color, zorder=2)
ax.add_patch(torso)

# Pas
belt_width = 2.5 * body_size
belt_y = -2.5 * body_size
belt = patches.Rectangle((-1.25 * body_size, belt_y), belt_width, 0.4, color='black', zorder=3)
ax.add_patch(belt)

# Klamra pasa
buckle_outer = patches.Rectangle((-0.3, belt_y - 0.1), 0.6, 0.6, color='#F1C40F', zorder=4)
buckle_inner = patches.Rectangle((-0.15, belt_y + 0.05), 0.3, 0.3, color=outfit_color, zorder=5)
ax.add_patch(buckle_outer)
ax.add_patch(buckle_inner)

# --- RĘCE ---
arm_radius = 0.9 * body_size
arm_l = patches.Wedge((-0.8 * body_size, -1.8 * body_size), arm_radius, 110, 250, color=outfit_color, width=0.4 * body_size, zorder=3)
glove_l = patches.Circle((-1.1 * body_size, -1.8 * body_size), 0.25 * body_size, color='white', zorder=4)
ax.add_patch(arm_l)
ax.add_patch(glove_l)

arm_r = patches.Wedge((0.8 * body_size, -1.8 * body_size), arm_radius, -70, 70, color=outfit_color, width=0.4 * body_size, zorder=3)
glove_r = patches.Circle((1.3 * body_size, -1.4 * body_size), 0.25 * body_size, color='white', zorder=4)
ax.add_patch(arm_r)
ax.add_patch(glove_r)

# --- GŁOWA I TWARZ ---
face = patches.Circle((0, 0), 1.2, color='#FFDBAC', zorder=3)
ax.add_patch(face)

# --- BRODA (Rosnąca) ---
beard_bottom_y = -0.2 - beard_length
beard = patches.Polygon([[-1.2, -0.2], [1.2, -0.2], [0, beard_bottom_y]], color='white', zorder=4)
ax.add_patch(beard)

beard_round1 = patches.Circle((-0.5, -0.8), 0.6, color='white', zorder=4)
beard_round2 = patches.Circle((0.5, -0.8), 0.6, color='white', zorder=4)
beard_round3 = patches.Circle((0, beard_bottom_y + 0.6), 0.6, color='white', zorder=4)
ax.add_patch(beard_round1)
ax.add_patch(beard_round2)
ax.add_patch(beard_round3)

# Wąsy
moustache_left = patches.Ellipse((-0.3, -0.3), 0.8, 0.3, angle=-15, color='white', zorder=6)
moustache_right = patches.Ellipse((0.3, -0.3), 0.8, 0.3, angle=15, color='white', zorder=6)
ax.add_patch(moustache_left)
ax.add_patch(moustache_right)

# Oczy
eye_left = patches.Circle((-0.4, 0.3), 0.12, color='black', zorder=5)
eye_right = patches.Circle((0.4, 0.3), 0.12, color='black', zorder=5)
ax.add_patch(eye_left)
ax.add_patch(eye_right)

# Nos
nose = patches.Circle((0, 0.05), 0.2, color='#E74C3C', zorder=7)
ax.add_patch(nose)

# Policzki
cheek_left = patches.Circle((-0.7, 0.05), 0.25, color='#FF9999', alpha=0.5, zorder=5)
cheek_right = patches.Circle((0.7, 0.05), 0.25, color='#FF9999', alpha=0.5, zorder=5)
ax.add_patch(cheek_left)
ax.add_patch(cheek_right)

# --- CZAPKA ---
hat = patches.Polygon([[-1.2, 0.6], [1.2, 0.6], [0, 2.8]], color=outfit_color, zorder=5)
ax.add_patch(hat)
hat_brim = patches.Rectangle((-1.3, 0.4), 2.6, 0.35, color='white', zorder=6)
ax.add_patch(hat_brim)
pompon = patches.Circle((0, 2.8), 0.25, color='white', zorder=6)
ax.add_patch(pompon)

# Ustawienia widoku
ax.set_xlim(-4, 4)
ax.set_ylim(-6.0, 4.0)
ax.set_aspect('equal')
ax.axis('off')

# Wyświetlanie rysunku
st.pyplot(fig)
