# Lamp Generator

Petit outil Maya développé pour le TP4 du cours NAND403. Il ajoute un shelf **LampGenerator** avec un bouton qui ouvre une fenêtre PySide6 permettant de générer une lampe à partir de meshes FBX.

## Installation

1. Copie **`LampGenerator.mod`** et le dossier **`lamp_creator`** dans le dossier `modules` de Maya, côte à côte : `C:\Users\<nom>\Documents\maya\2025\modules`

> Note : Si le dossier `modules` n'existe pas, crée-le.

2. Copie le dossier **`meshes`**, contenant les fichiers FBX fournis, directement sur le Bureau (*Desktop*) de ton ordinateur.

> Note : Tu peux ajouter tes propres fichiers FBX dans ce dossier si tu le souhaites. Assure-toi toutefois qu'ils respectent la même nomenclature que les fichiers déjà fournis afin que l'outil puisse les reconnaître correctement.

3. Redémarre Maya complètement (un module n'est lu qu'au démarrage).
4. L'outil **LampGenerator** devrait être disponible dans Maya.

## Utilisation

1. Clique sur le bouton **LampGenerator** pour ouvrir la fenêtre de l'outil.
2. Sélectionne les meshes FBX souhaités pour les trois parties de la lampe : haut, milieu et base.
3. Ajuste l'échelle de chaque partie selon tes besoins.
4. Active **Randomize** pour sélectionner aléatoirement les meshes disponibles.
5. Clique sur **Generate** pour importer et assembler la lampe dans la scène.
6. Utilise le slider d'échelle pour ajuster la taille de la base de la lampe après sa génération.