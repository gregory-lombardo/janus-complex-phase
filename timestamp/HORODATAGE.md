# Horodatage et dépôt

Auteur : Gregory Lombardo. Version 0.3, 21 décembre 2026.

Trois horodatages complémentaires sont recommandés. Aucun ne peut être fait à ta place sans tes comptes : ce sont tes identifiants Zenodo et GitHub qui signent le dépôt.

## 1. Zenodo, horodatage et DOI

1. Créer un compte sur https://zenodo.org, ou se connecter avec GitHub ou ORCID.
2. New upload.
3. Déposer le fichier `lombardo_janus_complex_phase_v0.3.pdf`, et si tu veux l'archive complète `janus_complex_phase_zenodo_github_v0.3.zip`.
4. Recopier les métadonnées depuis `zenodo/metadata.json` : titre, auteur Lombardo, Gregory, affiliation Independent researcher, type Preprint, licence CC BY 4.0, version 0.3.0, mots-clés.
5. Publier. Zenodo attribue un DOI et une date de dépôt infalsifiable. Noter le DOI dans le README et dans CITATION.cff.

Attention : un dépôt Zenodo publié ne se supprime pas facilement. Relire le PDF avant de publier. On peut d'abord enregistrer en brouillon, vérifier, puis publier.

## 2. GitHub, dépôt et release

1. Créer un dépôt public nommé par exemple `janus-complex-phase`.
2. Y pousser le contenu du dossier `janus_complex_phase`.
3. Créer une release avec le tag `v0.3.0` et y attacher le PDF et le zip.
4. Optionnel mais recommandé : connecter GitHub à Zenodo dans les réglages Zenodo, rubrique GitHub, puis activer le dépôt. Chaque release GitHub crée alors automatiquement un dépôt Zenodo avec DOI. Dans ce cas, ne pas déposer aussi manuellement le même contenu, pour éviter deux DOI concurrents. Choisir une voie : soit dépôt Zenodo manuel du PDF et du zip, soit release GitHub archivée par Zenodo.

## 3. OpenTimestamps, preuve d'antériorité indépendante

Le fichier `SHA256SUMS.txt` contient les empreintes SHA-256 des fichiers du paquet. Pour horodater une empreinte sur la blockchain Bitcoin via OpenTimestamps :

1. Aller sur https://opentimestamps.org et déposer le PDF, ou le fichier SHA256SUMS.txt.
2. Télécharger le fichier `.ots` produit et le conserver avec le paquet, idéalement dans le dépôt GitHub, dossier `timestamp/`.
3. La preuve devient complète après quelques heures, quand l'attestation Bitcoin est confirmée. Le site permet ensuite de vérifier le fichier d'origine avec son `.ots`.

En ligne de commande, si le client est installé : `ots stamp lombardo_janus_complex_phase_v0.3.pdf`, puis plus tard `ots upgrade` et `ots verify`.

## Ordre conseillé

1. Relire le PDF.
2. Horodater le PDF sur OpenTimestamps et garder le `.ots`.
3. Pousser sur GitHub, créer la release v0.3.0.
4. Archiver la release sur Zenodo, ou déposer manuellement sur Zenodo.
5. Ajouter le DOI obtenu dans le README, CITATION.cff et la page Zenodo du manuscrit si une version 0.3.1 est déposée ensuite.
