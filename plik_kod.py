%%writefile app.py
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

st.set_page_config(page_title="Interaktywny Mikołaj", page_icon="🎅", layout="centered")

st.title("🎅 Interaktywny Święty Mikołaj")
st.write("Dostosuj wygląd Mikołaja za pomocą poniższych suwaków!")

# Suwaki do interakcji
beard_length = st.slider("Długość brody", min_value=0.5, max_value=3.5, value=2.0, step=0.1)
bag_size = st.slider("Wielkość worka z prezentami", min_value=0.5, max_value=2.5, value=1.0, step=0.1)

# Tworzenie rysunku matplotlib
fig, ax = plt.subplots(figsize=(8, 10), facecolor='#0B132B')
ax.set_facecolor('#0B132B')

# --- ŚNIEŻYNKI / GWIAZDKI ---
np.random.seed(42)
for _ in range(60):
    x = np.random.uniform(-3, 3)
    y = np.random.uniform(-5.5, 3.5)
    if not (abs(x) < 1.4 and y > -4.5 and y < 2.5):
        size = np.random.uniform(0.015, 0.06)
        alpha = np.random.uniform(0.4, 0.9)
        flake = patches.Circle((x, y), size, color='white', alpha=alpha, zorder=0)
        ax.add_patch(flake)

# --- WOREK Z PREZENTAMI (skalowany suwakiem) ---
bag_width = 1.8 * bag_size
bag_height = 2.2 * bag_size
bag_x = -1.3 - (bag_size - 1.0) * 0.4
bag_y = -2.5 - (bag_size - 1.0) * 0.5

bag_body = patches.Ellipse((bag_x, bag_y), bag_width, bag_height, angle=20, color='#8B5A2B', zorder=1)
ax.add_patch(bag_body)

# Wiązanie worka
bag_tie = patches.Circle((bag_x + 0.6, bag_y + 0.9), 0.25 * bag_size, color='#CD853F', zorder=1.5)
ax.add_patch(bag_tie)
bag_ribbon = patches.Polygon([
    [bag_x + 0.5, bag_y + 1.0],
    [bag_x + 0.8, bag_y + 1.0],
    [bag_x + 0.6, bag_y + 0.7]
], color='#E74C3C', zorder=2)
ax.add_patch(bag_ribbon)

# --- NOGI I BUTY ---
leg_l = patches.Rectangle((-0.6, -4.8), 0.4, 1.2, color='#E74C3C', zorder=1)
boot_l = patches.Ellipse((-0.5, -4.8), 0.7, 0.4, color='black', zorder=2)
ax.add_patch(leg_l)
ax.add_patch(boot_l)

leg_r = patches.Rectangle((0.2, -4.8), 0.4, 1.2, color='#E74C3C', zorder=1)
boot_r = patches.Ellipse((0.5, -4.8), 0.7, 0.4, color='black', zorder=2)
ax.add_patch(leg_r)
ax.add_patch(boot_r)

# --- BRZUCH (TUŁÓW) ---
torso = patches.Ellipse((0, -2.3), 2.6, 3.2, color='#E74C3C', zorder=2)
ax.add_patch(torso)

# Pas
belt = patches.Rectangle((-1.25, -2.5), 2.5, 0.4, color='black', zorder=3)
ax.add_patch(belt)
# Klamra pasa
buckle_outer = patches.Rectangle((-0.3, -2.6), 0.6, 0.6, color='#F1C40F', zorder=4)
buckle_inner = patches.Rectangle((-0.15, -2.45), 0.3, 0.3, color='#E74C3C', zorder=5)
ax.add_patch(buckle_outer)
ax.add_patch(buckle_inner)

# --- RĘCE ---
arm_l = patches.Wedge((-0.8, -1.8), 0.9, 110, 250, color='#E74C3C', width=0.4, zorder=3)
glove_l = patches.Circle((-1.1, -1.8), 0.25, color='white', zorder=4)
ax.add_patch(arm_l)
ax.add_patch(glove_l)

arm_r = patches.Wedge((0.8, -1.8), 0.9, -70, 70, color='#E74C3C', width=0.4, zorder=3)
glove_r = patches.Circle((1.3, -1.4), 0.25, color='white', zorder=4)
ax.add_patch(arm_r)
ax.add_patch(glove_r)

# --- GŁOWA I TWARZ ---
face = patches.Circle((0, 0), 1.2, color='#FFDBAC', zorder=3)
ax.add_patch(face)

# --- BRODA (Rosnąca na żądanie) ---
# Dynamicznie dopasowujemy dolny wierzchołek trójkąta brody za pomocą suwaka
beard_bottom_y = -0.2 - beard_length
beard = patches.Polygon([[-1.2, -0.2], [1.2, -0.2], [0, beard_bottom_y]], color='white', zorder=4)
ax.add_patch(beard)

# Puszyste elementy brody u góry i po bokach
beard_round1 = patches.Circle((-0.5, -0.8), 0.6, color='white', zorder=4)
beard_round2 = patches.Circle((0.5, -0.8), 0.6, color='white', zorder=4)
# Dodatkowy dolny puszysty element przesuwający się wraz z długością brody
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
hat = patches.Polygon([[-1.2, 0.6], [1.2, 0.6], [0, 2.8]], color='#E74C3C', zorder=5)
ax.add_patch(hat)
hat_brim = patches.Rectangle((-1.3, 0.4), 2.6, 0.35, color='white', zorder=6)
ax.add_patch(hat_brim)
pompon = patches.Circle((0, 2.8), 0.25, color='white', zorder=6)
ax.add_patch(pompon)

# Ustawienia widoku
ax.set_xlim(-4, 4)
ax.set_ylim(-5.5, 3.5)
ax.set_aspect('equal')
ax.axis('off')

# Wyświetlanie w aplikacji Streamlit
st.pyplot(fig)
