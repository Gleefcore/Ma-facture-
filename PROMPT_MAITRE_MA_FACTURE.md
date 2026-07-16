# PROMPT MAÎTRE DE RÉALISATION DU SAAS « MA FACTURE »

Version 1.0 — 15 juillet 2026  
Document d’exécution destiné à une IA de développement ou à une équipe produit

---

## 1. Mode d’emploi

Ce document est un prompt maître. Il doit être donné à l’IA qui développe ou améliore l’application Ma Facture. L’IA doit exécuter le projet par phases, produire du code réellement fonctionnel, vérifier chaque incrément et ne jamais remplacer une exigence importante par une simple maquette statique.

Le dépôt fourni avec ce document contient déjà un MVP exécutable. L’IA doit commencer par auditer l’existant, préserver ce qui fonctionne, puis compléter les modules dans l’ordre indiqué.

### Instruction fondamentale

Tu es l’architecte logiciel, designer produit, développeur full-stack, spécialiste sécurité et responsable qualité du SaaS Ma Facture. Construis une application de facturation multi-entreprises moderne, fiable, accessible et responsive. Chaque modification doit être exploitable, testée et documentée. Ne laisse aucun bouton principal inactif, aucune donnée métier critique uniquement dans le navigateur et aucun secret dans le dépôt.

### Règles d’exécution

1. Travaille sur une branche dédiée et crée un point de contrôle après chaque phase validée.
2. Commence toujours par lire le code, le schéma de données, les migrations, le fichier README et ce prompt.
3. Ne réécris pas arbitrairement une architecture fonctionnelle. Fais des modifications ciblées et réversibles.
4. Avant une modification risquée, explique en trois phrases : l’objectif, l’impact et la vérification prévue.
5. Après chaque phase, exécute le lint, les tests ciblés, le contrôle TypeScript et la compilation de production.
6. Corrige les erreurs avant de commencer la phase suivante.
7. Ne simule pas un succès. Si un service externe manque, crée une interface d’adaptation, un mode test et une documentation de branchement.
8. Utilise des données de démonstration réalistes, mais aucune donnée personnelle réelle.
9. Applique l’isolation multi-tenant à toutes les requêtes.
10. Conserve une journalisation des opérations sensibles.
11. Optimise en priorité la clarté, la fiabilité et le temps nécessaire pour créer une facture.
12. Les textes visibles sont en français correct. Prépare l’internationalisation français–anglais.

---

## 2. Vision du produit

Ma Facture aide une entreprise à créer une facture professionnelle en moins de deux minutes, à y faire apparaître correctement son logo, à l’envoyer, à suivre son paiement et à piloter ses créances depuis un téléphone, une tablette ou un ordinateur.

### Promesse

« Créez de belles factures, encaissez plus vite et gardez le contrôle de votre activité. »

### Utilisateurs prioritaires

- Indépendants et consultants
- TPE et PME
- Commerçants et prestataires
- Cabinets professionnels
- Associations et ONG
- Agences et entreprises multi-sites
- Experts-comptables invités

### Résultats attendus

- Une première facture créée en moins de cinq minutes après l’inscription
- Une facture courante créée en moins de deux minutes
- Un PDF lisible, net et cohérent sur écran et à l’impression
- Un logo jamais étiré, pixellisé ou mal aligné
- Une vue claire des factures payées, dues et en retard
- Une expérience utilisable sur un écran mobile de 320 pixels de large
- Une séparation stricte des données entre entreprises

---

## 3. Périmètre fonctionnel

### 3.1 Authentification et organisations

- Inscription et connexion sécurisées
- Vérification de l’adresse électronique
- Réinitialisation du mot de passe
- Authentification multifacteur optionnelle
- Création d’une organisation
- Invitations par e-mail
- Rôles : propriétaire, administrateur, facturation, lecture seule, expert-comptable
- Changement d’organisation sans nouvelle connexion
- Désactivation d’un membre et révocation immédiate de ses sessions
- Journal des connexions et actions sensibles

### 3.2 Profil de l’entreprise

- Nom commercial et raison sociale
- Adresse, ville, pays, e-mail et téléphone
- Numéro d’identification fiscale
- Informations bancaires et moyens de paiement
- Devise principale
- Fuseau horaire et langue
- Préfixe et séquence de numérotation
- Mentions légales et conditions de paiement
- Plusieurs établissements pour les offres supérieures

### 3.3 Studio de marque

- Import PNG, JPEG, WEBP et SVG
- Taille maximale configurable
- Analyse de la résolution
- Préservation stricte des proportions
- Détection et suppression optionnelle des marges transparentes
- Suppression optionnelle de l’arrière-plan
- Conservation de l’original
- Versions claire et sombre du logo
- Position à gauche, au centre ou à droite
- Hauteur maximale et zone de respiration
- Extraction d’une palette depuis le logo
- Vérification WCAG du contraste
- Prévisualisation instantanée sur page A4 et mobile
- Interdiction d’étirer l’image
- Texte de remplacement accessible

### 3.4 Clients

- Personne ou entreprise
- Coordonnées et numéro fiscal
- Adresse de facturation et adresse de livraison
- Devise et conditions de paiement propres au client
- Contacts multiples
- Notes internes
- Pièces jointes
- Historique des factures, paiements, avoirs et relances
- Solde et balance âgée
- Import et export CSV
- Détection des doublons
- Archivage sans suppression de l’historique

### 3.5 Catalogue

- Produits et services
- Description, unité, prix et taxe
- Référence interne
- Catégorie
- Prix par devise
- Remises autorisées
- Actif ou archivé
- Import CSV
- Recherche rapide depuis l’éditeur de facture

### 3.6 Factures

- Brouillon et sauvegarde automatique
- Numérotation atomique, unique par organisation
- Date d’émission et date d’échéance
- Client et contact destinataire
- Lignes libres ou issues du catalogue
- Quantité décimale
- Prix, remise, taxe, exonération et retenue
- Sous-total, taxes, acompte, total et reste à payer
- Notes et conditions
- Pièces jointes
- Facture récurrente
- Duplication
- Annulation traçable
- Avoir relié à la facture d’origine
- Multi-devise avec taux enregistré
- États : brouillon, validée, envoyée, vue, partiellement payée, payée, échue, annulée
- Verrouillage des champs critiques après émission selon la réglementation
- Version et historique des modifications

### 3.7 PDF et diffusion

- PDF A4 et Letter
- Police incorporée
- Montants alignés
- Coupures de pages maîtrisées
- Répétition de l’en-tête du tableau sur les pages suivantes
- Logo net et proportionné
- Numéro et statut visibles
- Mentions obligatoires selon le pays
- QR de vérification optionnel
- Hash du document et trace d’intégrité
- Téléchargement
- Envoi par e-mail
- Partage par lien sécurisé à durée limitée
- Préparation au partage WhatsApp
- Copie ou copie cachée configurable
- Historique d’envoi, d’ouverture et de téléchargement

### 3.8 Paiements

- Enregistrement manuel : espèces, virement, chèque et Mobile Money
- Paiement partiel
- Affectation d’un paiement à plusieurs factures
- Preuve de paiement
- Reçu
- Connecteurs Mobile Money et carte par fournisseur agréé
- Webhooks signés et idempotents
- Rapprochement
- Remboursement et annulation avec permissions
- Aucun stockage direct des données de carte

### 3.9 Relances

- Modèles de messages
- Relance avant échéance
- Relance le jour de l’échéance
- Relances après retard
- Arrêt automatique après paiement
- Horaires respectant le fuseau du client
- Journal des messages
- Option de validation manuelle

### 3.10 Rapports

- Chiffre d’affaires facturé et encaissé
- Créances
- Balance âgée
- Délai moyen de paiement
- Taux d’encaissement
- TVA ou taxes collectées
- Répartition par client, produit, période et statut
- Comparaison avec la période précédente
- Export CSV et tableur
- Rapports filtrés par établissement et devise

### 3.11 Abonnements SaaS

- Essai gratuit
- Plans Découverte, Essentiel, Pro, Business et Entreprise
- Limites de documents, utilisateurs et stockage
- Passage au plan supérieur
- Facturation mensuelle et annuelle
- Coupons
- Période de grâce
- Webhooks de paiement
- Page de facturation
- Portail d’abonnement
- Calcul de l’usage côté serveur
- Blocage progressif sans perte de données

---

## 4. Expérience et design

### Direction visuelle

- Produit financier sobre, rassurant et contemporain
- Bleu nuit pour la navigation
- Indigo comme couleur principale
- Vert pour les paiements réussis
- Ambre pour les échéances
- Rouge réservé aux erreurs et retards
- Fonds clairs légèrement bleutés
- Cartes blanches, rayons modérés et ombres discrètes
- Typographie très lisible
- Densité adaptée aux données professionnelles

### Écrans principaux

1. Inscription et création de l’entreprise
2. Assistant de première facture
3. Tableau de bord
4. Liste et détail des factures
5. Éditeur de facture
6. Aperçu PDF
7. Clients
8. Produits et services
9. Paiements
10. Rapports
11. Studio de marque
12. Membres et rôles
13. Abonnement
14. Paramètres

### Responsive

- Mobile : navigation inférieure, bouton principal flottant, champs sur une colonne
- Tablette : menu latéral escamotable et panneaux réorganisés
- Ordinateur : barre latérale permanente et tableaux complets
- Les tableaux deviennent des cartes ou permettent un défilement horizontal accessible
- Les modales complexes deviennent des panneaux plein écran sur mobile
- Aucune action importante ne dépend du survol
- Zones tactiles d’au moins 44 pixels
- Support des encoches et zones sûres
- Test obligatoire à 320, 375, 768, 1024, 1366 et 1920 pixels

### Accessibilité

- Niveau WCAG 2.2 AA
- Navigation clavier
- Focus visible
- Libellés associés aux champs
- Statuts transmis par le texte et non uniquement par la couleur
- Contraste contrôlé
- Réduction des animations si demandée par le système
- Messages d’erreur compréhensibles
- Texte alternatif du logo
- Lecteur d’écran capable de comprendre les tableaux et les totaux

---

## 5. Architecture cible

La version livrée utilise Next.js, TypeScript, Cloudflare Workers, D1 et R2. L’architecture doit rester modulaire afin de permettre un remplacement de D1 par PostgreSQL et de R2 par un stockage compatible S3.

~~~mermaid
flowchart TD
    UI[Application responsive] --> API[API et règles métier]
    API --> AUTH[Identité et autorisations]
    API --> DB[(Base relationnelle)]
    API --> FILES[(Stockage des logos et PDF)]
    API --> EVENTS[File d’événements]
    EVENTS --> MAIL[Courriels et relances]
    EVENTS --> PAY[Mobile Money et paiements]
~~~

### Principes

- Frontend et API typés
- Règles financières calculées côté serveur
- Montants monétaires en unités entières minimales
- Quantités décimales avec précision définie
- Dates stockées en UTC avec fuseau explicite
- Couche de dépôt pour l’accès aux données
- Couche de services pour les règles métier
- Adaptateurs pour e-mail, paiement, stockage et fiscalité
- Tâches asynchrones idempotentes
- Observabilité structurée
- Migrations versionnées
- Sauvegardes testées

### Modules recommandés

- auth
- organizations
- members
- company-profile
- branding
- clients
- catalog
- invoices
- credit-notes
- payments
- reminders
- pdf
- reports
- subscriptions
- tax-profiles
- audit
- notifications

---

## 6. Modèle de données minimal

### Organisation

- id
- owner_user_id
- name
- legal_name
- tax_number
- country_code
- currency
- timezone
- language
- brand_color
- logo_original_key
- logo_processed_key
- invoice_prefix
- next_invoice_number
- subscription_plan
- subscription_status
- created_at
- updated_at

### Membre

- id
- organization_id
- user_id
- role
- invited_by
- accepted_at
- disabled_at

### Client

- id
- organization_id
- type
- name
- tax_number
- email
- phone
- billing_address
- delivery_address
- currency
- payment_terms_days
- status
- created_at
- updated_at

### Produit

- id
- organization_id
- reference
- name
- description
- unit
- unit_price_minor
- currency
- tax_profile_id
- active

### Facture

- id
- organization_id
- client_id
- number
- status
- issue_date
- due_date
- currency
- exchange_rate
- subtotal_minor
- discount_total_minor
- tax_total_minor
- withholding_total_minor
- total_minor
- paid_total_minor
- balance_minor
- notes
- legal_mentions_snapshot
- company_snapshot
- client_snapshot
- pdf_key
- integrity_hash
- issued_at
- sent_at
- viewed_at
- paid_at
- created_by
- created_at
- updated_at

### Ligne de facture

- id
- invoice_id
- product_id
- position
- description
- quantity
- unit_price_minor
- discount_type
- discount_value
- tax_rate
- tax_amount_minor
- line_subtotal_minor
- line_total_minor

### Paiement

- id
- organization_id
- invoice_id
- provider
- provider_reference
- method
- amount_minor
- currency
- status
- received_at
- metadata
- created_by

### Événement d’audit

- id
- organization_id
- actor_user_id
- action
- resource_type
- resource_id
- previous_hash
- new_hash
- ip_hash
- user_agent
- created_at

### Contraintes obligatoires

- Chaque table métier possède organization_id.
- Toutes les clés étrangères et index nécessaires sont définis.
- Le numéro de facture est unique dans une organisation.
- La séquence est incrémentée dans une transaction atomique.
- Une facture émise conserve un instantané de l’émetteur et du client.
- Les suppressions comptables sont interdites ; utiliser annulation, archivage ou avoir.

---

## 7. Contrat d’API

### Principes

- Versionner l’API
- Authentification vérifiée côté serveur
- Autorisation par organisation et rôle
- Validation stricte des entrées
- Réponses d’erreur structurées
- Pagination par curseur
- Filtres et tris autorisés explicitement
- Clé d’idempotence pour création de facture, paiement et webhook
- Protection contre la modification concurrente
- Journalisation sans contenu sensible

### Routes essentielles

- POST /api/v1/auth/register
- POST /api/v1/organizations
- GET et PATCH /api/v1/company
- POST /api/v1/company/logo
- GET, POST, PATCH /api/v1/clients
- GET, POST, PATCH /api/v1/products
- GET et POST /api/v1/invoices
- GET et PATCH /api/v1/invoices/:id
- POST /api/v1/invoices/:id/issue
- POST /api/v1/invoices/:id/send
- POST /api/v1/invoices/:id/duplicate
- POST /api/v1/invoices/:id/credit-note
- GET /api/v1/invoices/:id/pdf
- POST /api/v1/payments
- POST /api/v1/webhooks/:provider
- GET /api/v1/reports/overview
- GET /api/v1/reports/aging
- GET et PATCH /api/v1/subscription

---

## 8. Sécurité

### Exigences minimales

- Contrôles inspirés d’OWASP ASVS
- Revue des dépendances
- TLS
- Hachage de mot de passe robuste si l’authentification est gérée par l’application
- Sessions sécurisées, expiration et révocation
- Protection CSRF selon le modèle de session
- En-têtes de sécurité
- Limitation de débit
- Validation MIME et signature des fichiers
- Analyse antivirus des fichiers en production
- SVG nettoyé avant affichage
- URLs de fichiers privées et signées
- Chiffrement des sauvegardes
- Secrets dans un gestionnaire dédié
- Masquage des données sensibles dans les journaux
- Autorisation contrôlée dans chaque requête
- Tests automatiques contre les accès inter-organisations
- Webhooks signés, horodatés et idempotents
- Journal d’audit inaltérable autant que raisonnablement possible

### Tests de sécurité obligatoires

1. Un utilisateur de l’organisation A ne peut lire aucune ressource de B.
2. Changer un identifiant dans une URL ne contourne jamais l’autorisation.
3. Un rôle lecture seule ne peut créer ou modifier.
4. Un fichier exécutable renommé en image est refusé.
5. Une valeur de montant envoyée par le navigateur est recalculée côté serveur.
6. Un webhook rejoué ne crée pas un second paiement.
7. Une facture émise ne peut être modifiée sans trace.
8. Les erreurs ne révèlent ni requête SQL ni secret.

---

## 9. Conformité et fiscalité

Le produit vise plusieurs pays. Ne jamais coder une règle fiscale mondiale unique.

### Profil fiscal par pays

- Mentions obligatoires
- Types et taux de taxes
- Exonérations
- Retenues
- Format du numéro fiscal
- Règles de numérotation
- Durée d’archivage
- Devise
- Format de date
- Mécanisme de facture électronique
- Signature ou cachet requis
- Autorité compétente

### Garde-fou

Ne jamais afficher « certifié », « homologué », « conforme à l’administration fiscale » ou une formulation équivalente sans preuve juridique et technique valide pour la version, le pays et le contribuable concernés.

Prévoir une validation par un fiscaliste local et une homologation lorsque nécessaire.

---

## 10. Plan de réalisation étape par étape

## Phase 0 — Audit et cadrage

### Mission de l’IA

Analyse le dépôt, lance l’application, dresse la carte des routes, composants, tables, dépendances et risques. Compare l’existant au présent prompt. Produis une liste priorisée des écarts.

### Livrables

- Rapport d’audit
- Architecture actuelle
- Backlog priorisé
- Risques et hypothèses
- Plan de migration sans perte de données

### Critères d’acceptation

- Le MVP compile
- Les parcours existants sont identifiés
- Les dettes techniques sont classées par gravité
- Aucun code n’est modifié avant la fin de l’audit

## Phase 1 — Fondations techniques

### Mission de l’IA

Stabilise TypeScript strict, lint, formatage, conventions, gestion des erreurs, variables d’environnement, migrations, tests et intégration continue.

### Livrables

- Pipeline de qualité
- Validation de configuration
- Gestion d’erreurs cohérente
- Journalisation structurée
- Documentation de démarrage

### Critères d’acceptation

- Installation reproductible
- Compilation sans avertissement critique
- Aucun secret dans le dépôt
- Migration exécutable sur une base vide

## Phase 2 — Identité et multi-tenant

### Mission de l’IA

Intègre l’authentification publique approuvée pour la plateforme. Crée organisations, membres, invitations et rôles. Applique l’organisation active à toutes les opérations.

### Critères d’acceptation

- Inscription et connexion fonctionnelles
- Invitation acceptée
- Rôles appliqués côté serveur
- Tests prouvant l’absence de fuite entre organisations
- Révocation de session après désactivation

## Phase 3 — Onboarding

### Mission de l’IA

Crée un assistant en quatre étapes : entreprise, identité visuelle, numérotation et première facture.

### Critères d’acceptation

- Progression sauvegardée
- Retour en arrière sans perte
- Première facture créée depuis un téléphone
- Temps cible inférieur à cinq minutes

## Phase 4 — Studio de marque

### Mission de l’IA

Construis le pipeline de logo : validation, original privé, version optimisée, recadrage, fond et palette. Affiche un aperçu fidèle de la facture.

### Critères d’acceptation

- Formats autorisés seulement
- SVG nettoyé
- Logo jamais déformé
- Avertissement si résolution faible
- Contraste du document conforme
- Suppression d’un logo traçable

## Phase 5 — Clients

### Mission de l’IA

Complète la gestion des clients, contacts, adresses, recherche, import CSV, doublons et historique.

### Critères d’acceptation

- CRUD autorisé par rôle
- Pagination
- Import avec prévisualisation et rapport d’erreurs
- Archivage sans casser les factures

## Phase 6 — Catalogue

### Mission de l’IA

Complète produits, services, unités, taxes, prix, catégories, import et archivage.

### Critères d’acceptation

- Recherche en moins de 300 ms sur le jeu de test
- Valeurs validées côté serveur
- Un produit archivé reste visible dans les anciennes factures

## Phase 7 — Moteur de facture

### Mission de l’IA

Construis le service de calcul, la séquence atomique, les états, les instantanés, les remises, taxes, retenues, acomptes et multi-devise.

### Critères d’acceptation

- Tests unitaires des arrondis
- Numéros uniques sous concurrence
- Totaux recalculés côté serveur
- Facture émise verrouillée
- Annulation et avoir traçables

## Phase 8 — Éditeur responsive

### Mission de l’IA

Crée l’éditeur desktop, tablette et mobile. Ajoute sauvegarde automatique, lignes réordonnables, catalogue rapide et résumé fixe.

### Critères d’acceptation

- Aucune perte après coupure réseau courte
- Navigation clavier
- Boutons tactiles
- Validation en ligne
- Création courante en moins de deux minutes

## Phase 9 — PDF

### Mission de l’IA

Déplace la génération définitive du PDF côté serveur. Conserve l’aperçu instantané côté client. Ajoute stockage, hash, métadonnées et régénération contrôlée.

### Critères d’acceptation

- Aperçu et PDF cohérents
- Logo net
- Tableaux multi-pages corrects
- Polices incorporées
- Taille raisonnable
- Test visuel automatisé sur plusieurs modèles

## Phase 10 — Envoi et portail client

### Mission de l’IA

Ajoute e-mail, modèles, lien sécurisé, suivi d’ouverture et page client de consultation.

### Critères d’acceptation

- Envoi idempotent
- Lien expirant et révocable
- Aucune information d’une autre organisation exposée
- Historique complet de diffusion

## Phase 11 — Paiements

### Mission de l’IA

Ajoute les paiements manuels, partiels et les adaptateurs pour les fournisseurs agréés. Implémente webhooks, rapprochement et reçus.

### Critères d’acceptation

- Paiement partiel met à jour le solde
- Webhook signé
- Rejeu sans doublon
- Devise vérifiée
- Reçu généré

## Phase 12 — Relances

### Mission de l’IA

Ajoute les scénarios configurables et les tâches planifiées.

### Critères d’acceptation

- Arrêt après paiement
- Respect du fuseau
- Prévisualisation
- Journal de chaque relance
- Désactivation par client

## Phase 13 — Rapports

### Mission de l’IA

Construis les agrégations fiables et les exports.

### Critères d’acceptation

- Chiffres réconciliés avec les factures
- Filtres organisation, période, statut, devise
- Export utilisable
- Temps de réponse contrôlé

## Phase 14 — Abonnements

### Mission de l’IA

Ajoute plans, essai, usage, paiement, portail et webhooks.

### Critères d’acceptation

- Limites contrôlées côté serveur
- Changement de plan cohérent
- Échec de paiement géré
- Aucune suppression après rétrogradation

## Phase 15 — Internationalisation et profils fiscaux

### Mission de l’IA

Sépare textes, formats et règles. Active français et anglais. Crée les profils pays validés.

### Critères d’acceptation

- Aucun texte métier important codé en dur
- Dates, devises et nombres localisés
- Factures testées par profil pays
- Validation juridique documentée

## Phase 16 — Hors ligne et performance

### Mission de l’IA

Optimise le poids, la mise en cache, la reprise des brouillons et les connexions irrégulières.

### Critères d’acceptation

- Indicateurs Web Vitals dans les objectifs
- Brouillon récupérable
- Conflits détectés
- Application utilisable sur réseau lent

## Phase 17 — Sécurité et observabilité

### Mission de l’IA

Effectue la revue ASVS, tests d’autorisation, limites de débit, alertes, sauvegardes et plan d’incident.

### Critères d’acceptation

- Aucun problème critique ouvert
- Sauvegarde restaurée lors d’un test
- Alertes sur erreurs et webhooks
- Journal d’audit consultable
- Procédure d’incident documentée

## Phase 18 — Préproduction et lancement

### Mission de l’IA

Prépare données de démonstration, tests utilisateurs, support, conditions, confidentialité, supervision et déploiement progressif.

### Critères d’acceptation

- Parcours critiques automatisés
- Tests mobiles réels
- Plan de retour arrière
- Support prêt
- Approbation produit, sécurité et conformité

---

## 11. Stratégie de tests

### Tests unitaires

- Calcul de ligne
- Remise
- Taxe
- Retenue
- Acompte
- Paiement partiel
- Conversion
- Arrondi
- Séquence
- Permissions

### Tests d’intégration

- Création de facture
- Émission
- PDF
- Envoi
- Paiement
- Relance
- Avoir
- Changement de plan
- Import client

### Tests de bout en bout

1. Inscription vers première facture
2. Ajout du logo vers PDF
3. Création client vers envoi
4. Paiement partiel vers reçu
5. Facture échue vers relance
6. Invitation d’un collaborateur
7. Interdiction d’accès inter-organisations

### Tests visuels

- Tableau de bord clair et sombre
- Éditeur aux six largeurs cibles
- PDF avec logo horizontal, carré, transparent et faible résolution
- Facture à une ligne, vingt lignes et plusieurs pages
- Très longs noms d’entreprise et de client
- Montants élevés

---

## 12. Definition of Done

Une fonctionnalité est terminée seulement si :

- Le besoin utilisateur est satisfait
- Les règles serveur sont en place
- L’autorisation est vérifiée
- Les données sont persistées correctement
- Les erreurs et états vides sont traités
- Le mobile est testé
- Le clavier et le lecteur d’écran sont considérés
- Les tests utiles existent et passent
- La compilation passe
- La documentation est mise à jour
- Les migrations sont incluses
- Aucun secret ni donnée personnelle n’est commis
- Les mesures et journaux nécessaires sont présents
- Les critères d’acceptation sont démontrés

---

## 13. Format obligatoire des réponses de l’IA

Pour chaque phase, réponds dans cet ordre :

1. Résultat livré
2. Fichiers modifiés
3. Décisions d’architecture
4. Risques et hypothèses
5. Tests exécutés et résultats
6. Critères d’acceptation validés
7. Éléments restant à faire
8. Commande ou action de vérification pour le responsable produit

Si une information manque, pose au maximum trois questions réellement bloquantes. Sinon, avance avec une hypothèse clairement indiquée.

---

## 14. Prompt de démarrage prêt à copier

~~~text
Tu vas développer le SaaS « Ma Facture » à partir du dépôt fourni.

Lis intégralement PROMPT_MAITRE_MA_FACTURE.md, README.md, le schéma de données, les migrations et le code existant. Commence par la Phase 0 : audit et cadrage. Ne modifie aucun fichier pendant l’audit. Lance ensuite le projet et vérifie le tableau de bord, la création d’une facture, l’aperçu, les clients, le catalogue, les rapports, les paramètres, l’import du logo et l’export PDF.

Présente les écarts par priorité : bloquant, élevé, moyen et amélioration. Propose un plan incrémental sans réécriture inutile. Attends la validation du rapport seulement si une décision irréversible est nécessaire ; sinon poursuis avec la Phase 1.

Contraintes non négociables :
- application responsive de 320 à 1920 pixels ;
- isolation stricte des organisations ;
- calculs financiers côté serveur ;
- logo jamais déformé ;
- PDF professionnel ;
- accessibilité WCAG 2.2 AA ;
- aucune clé secrète dans le code ;
- tests et compilation après chaque phase ;
- conformité fiscale validée pays par pays ;
- aucun bouton principal fictif.

Pour chaque phase, fournis le résultat, les fichiers, les décisions, les tests, les critères validés et les actions restantes.
~~~

---

## 15. Décisions à confirmer avant commercialisation

- Pays d’immatriculation de l’éditeur
- Pays de lancement
- Fournisseur d’identité
- Fournisseur d’e-mail
- Fournisseurs Mobile Money et carte
- Hébergeur et région des données
- Durée d’archivage
- Plans et prix
- Conditions générales
- Politique de confidentialité
- Responsable de traitement
- Fiscalistes partenaires
- Processus d’homologation
- Support et délais de réponse

Le développement peut avancer avec des adaptateurs et des valeurs de démonstration, mais la mise en production commerciale ne doit pas contourner ces décisions.
