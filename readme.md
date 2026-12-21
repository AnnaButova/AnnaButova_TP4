# Lamp Generator

Petit outil Maya développé pour le TP4 du cours NAND403. Avec cet outil, vous pouvez facilement generer des lampes avec un seul clic!

## Installation

1. Copiez **`LampGenerator.mod`** et le dossier **`lamp_creator`** dans le dossier `modules` de Maya, côte à côte : `C:\Users\<nom>\Documents\maya\[votre version de Maya]\modules`

> Note : Si le dossier `modules` n'existe pas, créez-le.

2. Copiez le dossier **`meshes`**, contenant les fichiers FBX fournis, directement sur le Bureau (*Desktop*) de votre ordinateur.

> Note : Vous pouvez ajouter vos propres fichiers FBX dans ce dossier si vous le souhaitez. Assurez-vous toutefois qu'ils respectent la même nomenclature que les fichiers déjà fournis afin que l'outil puisse les reconnaître correctement (top/middle/bottom_lamp_#).

3. Redémarrez Maya complètement (un module n'est lu qu'au démarrage).
4. L'outil **LampGenerator** devrait être disponible dans Maya.

## Utilisation

1. Cliquez sur le bouton **LampGenerator** pour ouvrir la fenêtre de l'outil.
2. Sélectionnez les meshes FBX souhaités pour les trois parties de la lampe : top, middle et bottom.
3. Ajustez l'échelle de chaque partie selon vos besoins.
4. Activez **Randomize** pour sélectionner aléatoirement les meshes disponibles.
5. Cliquez sur **Generate** pour importer et assembler la lampe dans la scène.
6. Utilisez le slider d'échelle pour ajuster la taille de la base de la lampe après sa génération.