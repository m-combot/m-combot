<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" width="100%" alt="Morgan Combot. A white racing drone flies down a 3D printed relief, from Rennes (2023) to Lille (2025). A dotted line leads on to Stockholm (planned for 2027)."></picture>

Engineering student at **Centrale Lille**, working on machine learning and its uses in energy. Centrale has selected me for its double degree in Machine Learning at **KTH, Stockholm** (2027–2029, KTH admission pending).

[LinkedIn](https://www.linkedin.com/in/morgan-combot) · [Version française](README.fr.md)

### Pick a learning rate

The relief above is a loss surface, printed in layers. My drone starts high up and has to reach the lowest point using gradient descent with momentum. How big should its steps be?

<details>
<summary><b>0.02</b>, careful</summary>
<br>

Stuck. The drone settles in a small hollow, a local minimum, and never sees the real one.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rate-small-dark.svg"><img src="assets/rate-small-light.svg" width="70%" alt="The drone stops in a hollow far from the target."></picture>

</details>

<details>
<summary><b>0.1</b>, balanced</summary>
<br>

It gets there. The drone has enough speed to cross the hollow, and reaches the lowest point in 11 steps.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rate-good-dark.svg"><img src="assets/rate-good-light.svg" width="70%" alt="The drone crosses the hollow and reaches the target."></picture>

</details>

<details>
<summary><b>0.5</b>, bold</summary>
<br>

Gone. The drone jumps past the lowest point and is off the map after 2 steps.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rate-large-dark.svg"><img src="assets/rate-large-light.svg" width="70%" alt="The drone overshoots the target and leaves the map."></picture>

</details>

### Projects

<table>
<tr>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-palier-dark.svg"><img src="assets/object-palier-light.svg" width="100%" alt=""></picture>
<br><b>Palier</b><br>
Training app that tells you when to add weight, reps or sets, exercise by exercise.<br>
<sub>JavaScript, Python, SQLite</sub>
</td>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-finance-dark.svg"><img src="assets/object-finance-light.svg" width="100%" alt=""></picture>
<br><b>Personal finance app</b><br>
Tracks budgets automatically and follows stocks in real time, with several user accounts.<br>
<sub>Python, FastAPI, MySQL</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-lowtech-dark.svg"><img src="assets/object-lowtech-light.svg" width="100%" alt=""></picture>
<br><b>Low-tech wiki</b><br>
Database and website for sustainable inventions. I lead the student team at Centrale Lille.<br>
<sub>MySQL/MariaDB, HTML, APIs</sub>
</td>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-next-dark.svg"><img src="assets/object-next-light.svg" width="100%" alt=""></picture>
<br><b>Next print: machine learning</b><br>
My upcoming ML projects will be published here.<br>
<sub>In preparation</sub>
</td>
</tr>
</table>

The code is still private. I am opening the repositories one at a time.

### Tools

**Data and ML:** Python, NumPy, Pandas, scikit-learn, SQL<br>
**Software:** C, FastAPI, Docker, Git<br>
**Mechanical design:** SolidWorks, Fusion 360, Onshape

Away from the keyboard, I design and fly racing drones (the white one is mine), 3D print parts and ride mountain bikes.

<sub>Every picture here is computed by <a href="draw.py">draw.py</a>, including the three flights.</sub>
