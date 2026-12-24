<picture><source media="(max-width: 899px)" srcset="assets/hero-fr-tall.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/hero-fr-wide-dark.svg"><img src="assets/hero-fr-wide-light.svg" width="100%" alt="Morgan Combot. Un drone de course blanc descend un relief imprimé en 3D. 1 : Lycée Chateaubriand, prépa MPSI-MP, 2023 à 2025. 2 : École Centrale de Lille, depuis 2025. 3 : KTH, Machine Learning, prévu en 2027."></picture>

Je suis élève ingénieur à l'**École Centrale de Lille** et je travaille sur le machine learning et ses usages dans l'énergie. Avant cela, j'ai fait deux ans de prépa (MPSI-MP) au **Lycée Chateaubriand**.

Prochaine étape : un double diplôme en Machine Learning à **KTH**, de 2027 à 2029. Centrale m'a retenu, l'admission à KTH est à venir.

[LinkedIn](https://www.linkedin.com/in/morgan-combot) · [English version](README.md)

### Projets

<table>
<tr>
<td width="34%"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-palier-dark.svg"><img src="assets/object-palier-light.svg" width="100%" alt=""></picture></td>
<td width="66%"><b>Palier</b><br>
Application de sport qui dit quand augmenter la charge, les répétitions ou les séries, exercice par exercice.<br>
<i>JavaScript, Python, SQLite</i></td>
</tr>
<tr>
<td width="34%"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-finance-dark.svg"><img src="assets/object-finance-light.svg" width="100%" alt=""></picture></td>
<td width="66%"><b>Application de finances personnelles</b><br>
Suit les budgets automatiquement et la bourse en temps réel, avec plusieurs comptes utilisateurs.<br>
<i>Python, FastAPI, MySQL</i></td>
</tr>
<tr>
<td width="34%"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-lowtech-dark.svg"><img src="assets/object-lowtech-light.svg" width="100%" alt=""></picture></td>
<td width="66%"><b>Wiki low-tech</b><br>
Base de données et site web d'inventions durables. Je dirige l'équipe étudiante à Centrale.<br>
<i>MySQL/MariaDB, HTML, API</i></td>
</tr>
<tr>
<td width="34%"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/object-next-dark.svg"><img src="assets/object-next-light.svg" width="100%" alt=""></picture></td>
<td width="66%"><b>Prochaine impression : machine learning</b><br>
Mes futurs projets de ML seront publiés ici.<br>
<i>En préparation</i></td>
</tr>
</table>

Le code est encore privé. J'ouvre les dépôts un par un.

### Choisissez un pas d'apprentissage

Le relief tout en haut est une fonction de perte, imprimée couche par couche. Mon drone part des hauteurs et cherche le point le plus bas par descente de gradient avec momentum. Quelle taille de pas lui donner ?

<details>
<summary><b>0,02</b>, prudent</summary>
<br>

Coincé. Le drone se pose dans un petit creux, un minimum local, et ne voit jamais le vrai.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rate-small-dark.svg"><img src="assets/rate-small-light.svg" width="560" alt="Le drone s'arrête dans un creux loin de la cible."></picture>

</details>

<details>
<summary><b>0,1</b>, équilibré</summary>
<br>

Arrivé. Le drone a assez d'élan pour franchir le creux et atteint le point le plus bas en 11 pas.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rate-good-dark.svg"><img src="assets/rate-good-light.svg" width="560" alt="Le drone franchit le creux et atteint la cible."></picture>

</details>

<details>
<summary><b>0,5</b>, audacieux</summary>
<br>

Perdu. Le drone saute par-dessus le point le plus bas et sort de la carte en 2 pas.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rate-large-dark.svg"><img src="assets/rate-large-light.svg" width="560" alt="Le drone dépasse la cible et quitte la carte."></picture>

</details>

### Outils

- **Data et ML :** Python, NumPy, Pandas, scikit-learn, SQL
- **Logiciel :** C, FastAPI, Docker, Git
- **Conception mécanique :** SolidWorks, Fusion 360, Onshape

En dehors du code : drones de course (le blanc est le mien), que je conçois et pilote, impression 3D et VTT.

Toutes les images sont calculées par [draw.py](draw.py), y compris les trois vols.
