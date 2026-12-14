SmartLogi Delivery Management System – FastAPI
Exposition d’une fonctionnalité IA sous forme de service backend exploitable.

À faire
Assigné le 14 déc.
Durée estimée
≈ 35 h
9 compétences
ID
Ilyas DOUGHMI
Travail individuel
1À faire
2En cours
3Rendu
4Évalué
Énoncé du brief
Contexte du projet
La société SmartLogi, spécialisée dans la livraison de colis à travers le Maroc, souhaite moderniser la gestion de ses opérations logistiques.

Actuellement, la société gère les livraisons manuellement à l’aide de fichiers Excel et de registres papier, ce qui engendre des erreurs de saisie, des pertes de données, des retards et un manque de visibilité sur le suivi des colis.

Votre société de services en développement logiciel est sollicitée pour concevoir et développer une solution web de gestion logistique nommée Smart Delivery Management System (SDMS).

L’application devra permettre à SmartLogi de :
Enregistrer les colis des clients expéditeurs.
Affecter les colis aux livreurs selon la zone de livraison.
Suivre le cycle de vie d’un colis jusqu’à sa livraison finale.
Fournir une traçabilité grâce à un historique des statuts.
Réduire les erreurs humaines et améliorer la fiabilité du suivi.
Objectifs
Centraliser la gestion des clients expéditeurs, destinataires, colis, livreurs et zones de livraison.
Suivre le flux d’un colis : création, collecte, stockage, transit, livraison.
Permettre la recherche et le filtrage des colis (statut, zone, ville, priorité).
Conserver un historique complet de chaque colis.
Fournir une API REST documentée.
Offrir un support client via un chatbot intégré à l’application.
Utilisateurs
Gestionnaire logistique : supervise les opérations, gère les livreurs et affecte les colis.

Livreur : consulte ses colis assignés et met à jour leur statut.

Client expéditeur : crée des demandes de livraison et consulte ses colis.

Destinataire : consulte le statut d’un colis qui lui est destiné (via son identifiant de colis).

User Stories (périmètre réduit)
Client expéditeur
Je veux créer une demande de livraison pour envoyer un colis à un destinataire.
Je veux consulter la liste de mes colis en cours et livrés.
Je veux poser mes questions à un chatbot de support (fonctionnement du service, signification des statuts, démarches) pour obtenir une réponse rapide.
Destinataire
Je veux consulter le statut d’un colis qui m’est destiné afin de savoir quand le recevoir.
Je veux poser mes questions à un chatbot de support pour obtenir une réponse rapide sur la réception de mon colis.
Livreur
Je veux voir la liste de mes colis assignés, avec leur priorité et leur zone.
Je veux mettre à jour le statut d’un colis au fur et à mesure de la collecte et de la livraison.
Gestionnaire logistique
Je veux voir toutes les demandes de livraison et les assigner à un livreur.
Je veux corriger ou supprimer des informations erronées sur un colis, un client ou un destinataire.
Je veux filtrer et paginer les colis par statut, zone, ville, priorité.
Je veux rechercher un colis, un client ou un livreur par mot-clé (nom, numéro, ville).
Je veux consulter l’historique complet d’un colis, avec toutes les étapes et commentaires.
Modèle métier / Tables principales
ClientExpéditeur : id, nom, prénom, email, téléphone, adresse
Destinataire : id, nom, prénom, email, téléphone, adresse
Livreur : id, nom, prénom, téléphone, véhicule, id_zone
Zone : id, nom, code_postal
Colis : id, description, poids, statut (créé, collecté, en stock, en transit, livré), priorité (basse, normale, haute), villedestination, idlivreur, idclientexpediteur, iddestinataire, idzone, cheminpreuvelivraison (nullable), date_creation
HistoriqueLivraison : id, idcolis, statut, datechangement, commentaire
Règle métier : chaque création de colis et chaque changement de statut ajoute automatiquement une ligne dans HistoriqueLivraison.

Exigences techniques
Technologies et outils
FastAPI pour l’API REST
Pydantic 2 pour la validation et la conversion des données (schémas d’entrée et de sortie)
SQLAlchemy 2 comme ORM
PostgreSQL comme base de données
Alembic pour créer et faire évoluer la base de données (migrations)
Mapping explicite : fonctions dédiées dans un fichier _mapper.py_ par module (modèle SQLAlchemy → schéma Pydantic)
Injection de dépendances avec _Depends()_
Documentation OpenAPI / Swagger générée automatiquement par FastAPI (/docs)
Logs avec le module _logging _de Python (actions importantes : création, affectation, changement de statut)
Pagination et tri pour toutes les listes importantes
Configuration via fichier ._env _(pydantic-settings), versioning Git/GitHub, suivi Jira
Chatbot de support client : consommation d’un modèle déjà déployé via son API REST, avec un client HTTP (_httpx_)
Architecture
Architecture monolithique modulaire, organisée par fonctionnalité (feature-based) avec une Clean Architecture légère : Router → Service → Repository → Base de données. Chaque module est autonome et contient ses propres routes, schémas, modèles, repository, service et mapper.

Contraintes et bonnes pratiques
Respect de la séparation en couches : un router ne contient aucune logique métier et un repository ne contient aucune règle métier.
Gestion centralisée des exceptions (exceptions métier personnalisées et handlers globaux).
Réponses d’erreur cohérentes (code HTTP adapté et message clair).
Respect de la PEP 8, typage des fonctions, noms explicites et packaging lisible.
Aucun secret dans le dépôt : utiliser .env et fournir un .env.example.
Modalités pédagogiques
Projet individuel
Début : 14/12/2026
Deadline : 18/12/2026
Modalités d'évaluation
Présentation de 30 minutes :
10 minutes : démonstration des fonctionnalités de l'application.
10 minutes : explication du code, de son organisation et de la modélisation.
5 minutes : mise en situation.
5 minutes : évaluation des savoirs (questions / réponses).
Critères de performance
Bonne qualité du code et structure du projet (architecture modulaire respectée).
Cycle de vie du colis fonctionnel, de la création à la livraison.
Historique des colis correctement maintenu.
Pagination et filtres fonctionnels sur la liste des colis.
Utilisation efficace de GitHub et Jira.
Chatbot de support fonctionnel et isolé du reste de l’application.
Livrables
1 à rendre
Dépôt GitHub contenant : Code source complet README.md (description, installation, lancement avec Docker, technologies, captures d’écran) Diagramme de classes UML Migrations Alembic Documentation Swagger / OpenAPI (accessible via /docs) Collection Postman