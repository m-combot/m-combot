<picture><source media="(max-width: 899px)" srcset="assets/hero-en-tall.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/hero-en-wide-dark.svg"><img src="assets/hero-en-wide-light.svg" width="100%" alt="Morgan Combot. A white racing drone flies down a 3D printed relief. 1: Lycée Chateaubriand, preparatory classes, 2023 to 2025. 2: École Centrale de Lille, since 2025. 3: KTH, Machine Learning, planned for 2027."></picture>

I am an engineering student at **École Centrale de Lille**, working on machine learning and its uses in energy. Before that, I spent two years in preparatory classes (MPSI-MP) at **Lycée Chateaubriand**.

Next step: a double degree in Machine Learning at **KTH**, from 2027 to 2029. Centrale has selected me for it, and KTH admission is pending.

[LinkedIn](https://www.linkedin.com/in/morgan-combot) · [Version française](README.fr.md)

### Projects

<table>
<tr>
<td width="34%"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-palier-dark.svg"><img src="assets/object-palier-light.svg" width="100%" alt=""></picture></td>
<td width="66%"><b>Palier</b><br>
Training app that tells you when to add weight, reps or sets, exercise by exercise.<br>
<i>JavaScript, Python, SQLite</i></td>
</tr>
<tr>
<td width="34%"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-finance-dark.svg"><img src="assets/object-finance-light.svg" width="100%" alt=""></picture></td>
<td width="66%"><b>Personal finance app</b><br>
Tracks budgets automatically and follows stocks in real time, with several user accounts.<br>
<i>Python, FastAPI, MySQL</i></td>
</tr>
<tr>
<td width="34%"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-lowtech-dark.svg"><img src="assets/object-lowtech-light.svg" width="100%" alt=""></picture></td>
<td width="66%"><b>Low-tech wiki</b><br>
Database and website for sustainable inventions. I lead the student team at Centrale.<br>
<i>MySQL/MariaDB, HTML, APIs</i></td>
</tr>
<tr>
<td width="34%"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-next-dark.svg"><img src="assets/object-next-light.svg" width="100%" alt=""></picture></td>
<td width="66%"><b>Next print: machine learning</b><br>
My upcoming ML projects will be published here.<br>
<i>In preparation</i></td>
</tr>
</table>

The code is still private. I am opening the repositories one at a time.

### Pick a learning rate

The relief at the top is a loss surface, printed in layers. My drone starts high up and looks for the lowest point using gradient descent with momentum. How big should its steps be?

<details>
<summary><b>0.02</b>, careful</summary>
<br>

Stuck. The drone settles in a small hollow, a local minimum, and never sees the real one.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rate-small-dark.svg"><img src="assets/rate-small-light.svg" width="560" alt="The drone stops in a hollow far from the target."></picture>

</details>

<details>
<summary><b>0.1</b>, balanced</summary>
<br>

It gets there. The drone has enough speed to cross the hollow, and reaches the lowest point in 11 steps.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rate-good-dark.svg"><img src="assets/rate-good-light.svg" width="560" alt="The drone crosses the hollow and reaches the target."></picture>

</details>

<details>
<summary><b>0.5</b>, bold</summary>
<br>

Gone. The drone jumps past the lowest point and is off the map after 2 steps.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rate-large-dark.svg"><img src="assets/rate-large-light.svg" width="560" alt="The drone overshoots the target and leaves the map."></picture>

</details>

### Tools

- **Data and ML:** Python, NumPy, Pandas, scikit-learn, SQL
- **Software:** C, FastAPI, Docker, Git
- **Mechanical design:** SolidWorks, Fusion 360, Onshape

Away from the keyboard, I design and fly racing drones (the white one is mine), 3D print parts and ride mountain bikes.

Every picture here is computed by [draw.py](draw.py), including the three flights.
