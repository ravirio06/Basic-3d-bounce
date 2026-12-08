# Milestone 3 — Basic 3D Bounce

Live interactive preview & clip evidence: **https://ravirio06.github.io/Basic-3d-bounce-github/**

## Pass Checklist Coverage
- **Ball & Ground Scene (`create_bounce_project.py`):** Creates a smooth sphere (`R = 0.50`) above a ground slab whose top surface sits strictly at `z = 0.0`, and saves `basic_3d_bounce.blend`.
- **Frame Plan (`24 fps`, frames `1–49`):**
  - **Frame 1 (Above Floor):** Center `Z = 3.50` (`Bottom = 3.00`)
  - **Frame 19 (Contact):** Center `Z = 0.50` (`Bottom = 0.00`)
  - **Frame 35 (Rebound Peak):** Center `Z = 2.10` (`Bottom = 1.60`)
  - **Frame 49 (Second Contact):** Center `Z = 0.50` (`Bottom = 0.00`)
- **No Floor Penetration:** Uses `VECTOR` handles at contact frames (`19`, `49`) and `AUTO_CLAMPED` at peaks (`1`, `35`) so the ball bottom never drops below `z = 0.0`.
- **Clip Evidence:** Playable low-resolution WebM clip (`docs/bounce_clip.webm`) and interactive 3D preview (`docs/index.html`).

## Run in Blender 4.5 LTS
1. Open Blender and switch to the **Scripting** workspace.
2. Open `create_bounce_project.py` and click **Run Script**.
3. Saves `basic_3d_bounce.blend` and renders `basic_3d_bounce_clip.mp4`.
