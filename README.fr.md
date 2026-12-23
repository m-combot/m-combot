<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" width="100%" alt="Morgan Combot. Un drone de course blanc descend un relief imprimé en 3D, de Rennes (2023) à Lille (2025). Des pointillés mènent à Stockholm (prévu en 2027)."></picture>

Élève ingénieur à **Centrale Lille**, je travaille sur le machine learning et ses usages dans l'énergie. Centrale m'a retenu pour le double diplôme en Machine Learning à **KTH, Stockholm** (2027-2029, admission KTH à venir).

[LinkedIn](https://www.linkedin.com/in/morgan-combot) · [English version](README.md)

### Choisissez un pas d'apprentissage

Le relief ci-dessus est une fonction de perte, imprimée couche par couche. Mon drone part des hauteurs et doit atteindre le point le plus bas par descente de gradient avec momentum. Quelle taille de pas lui donner ?

<details>
<summary><b>0,02</b>, prudent</summary>
<br>

Coincé. Le drone se pose dans un petit creux, un minimum local, et ne voit jamais le vrai.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rate-small-dark.svg"><img src="assets/rate-small-light.svg" width="70%" alt="Le drone s'arrête dans un creux loin de la cible."></picture>

</details>

<details>
<summary><b>0,1</b>, équilibré</summary>
<br>

Arrivé. Le drone a assez d'élan pour franchir le creux et atteint le point le plus bas en 11 pas.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rate-good-dark.svg"><img src="assets/rate-good-light.svg" width="70%" alt="Le drone franchit le creux et atteint la cible."></picture>

</details>

<details>
<summary><b>0,5</b>, audacieux</summary>
<br>

Perdu. Le drone saute par-dessus le point le plus bas et sort de la carte en 2 pas.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rate-large-dark.svg"><img src="assets/rate-large-light.svg" width="70%" alt="Le drone dépasse la cible et quitte la carte."></picture>

</details>

### Projets

<table>
<tr>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-palier-dark.svg"><img src="assets/object-palier-light.svg" width="100%" alt=""></picture>
<br><b>Palier</b><br>
Application de sport qui dit quand augmenter la charge, les répétitions ou les séries, exercice par exercice.<br>
<sub>JavaScript, Python, SQLite</sub>
</td>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-finance-dark.svg"><img src="assets/object-finance-light.svg" width="100%" alt=""></picture>
<br><b>Application de finances personnelles</b><br>
Suit les budgets automatiquement et la bourse en temps réel, avec plusieurs comptes utilisateurs.<br>
<sub>Python, FastAPI, MySQL</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-lowtech-dark.svg"><img src="assets/object-lowtech-light.svg" width="100%" alt=""></picture>
<br><b>Wiki low-tech</b><br>
Base de données et site web d'inventions durables. Je dirige l'équipe étudiante à Centrale Lille.<br>
<sub>MySQL/MariaDB, HTML, API</sub>
</td>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-next-dark.svg"><img src="assets/object-next-light.svg" width="100%" alt=""></picture>
<br><b>Prochaine impression : machine learning</b><br>
Mes futurs projets de ML seront publiés ici.<br>
<sub>En préparation</sub>
</td>
</tr>
</table>

Le code est encore privé. J'ouvre les dépôts un par un.

### Outils

**Data et ML :** Python, NumPy, Pandas, scikit-learn, SQL<br>
**Logiciel :** C, FastAPI, Docker, Git<br>
**Conception mécanique :** SolidWorks, Fusion 360, Onshape

En dehors du code : drones de course (le blanc est le mien), que je conçois et pilote, impression 3D et VTT.

<sub>Toutes les images sont calculées par <a href="draw.py">draw.py</a>, y compris les trois vols.</sub>
