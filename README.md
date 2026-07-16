# Ma Facture

Ma Facture est un MVP SaaS de facturation responsive conçu pour les entreprises, indépendants, associations et cabinets professionnels. Il permet de gérer les clients et le catalogue, de créer des factures personnalisées, d’importer le logo de l’entreprise, de suivre les encaissements et de générer un PDF professionnel.

## Fonctionnalités livrées

- Tableau de bord avec chiffre d’affaires, créances et suivi des statuts
- Gestion des clients
- Catalogue de produits et services
- Création de factures multi-lignes avec TVA
- Numérotation automatique des factures
- Statuts : brouillon, envoyée, payée, en retard et annulée
- Aperçu A4 de la facture
- Export PDF côté navigateur
- Import du logo en PNG, JPEG, WEBP ou SVG
- Couleur de marque et coordonnées configurables
- Rapports : facturation, encaissement, TVA et balance âgée
- Interface claire et sombre
- Mise en page adaptative pour ordinateur, tablette et mobile
- Stockage structuré dans Cloudflare D1
- Stockage des logos dans Cloudflare R2
- Isolation des données par propriétaire

## Technologies

- Next.js 16 et React 19
- TypeScript
- Tailwind CSS 4 et CSS adaptatif
- Vinext / Cloudflare Workers
- Cloudflare D1
- Cloudflare R2
- Drizzle ORM et migrations SQL
- jsPDF
- Lucide Icons

## Démarrage local

### Prérequis

- Node.js 22.13 ou version supérieure
- npm
- Linux, macOS ou WSL

### Installation

~~~bash
npm install
npm run dev
~~~

L’application démarre avec une entreprise de démonstration, quatre clients, trois services et quatre factures. Les tables sont initialisées automatiquement au premier chargement dans l’environnement local D1.

### Vérifications

~~~bash
npm run lint
npm run db:generate
npm run build
npm run validate:artifact
~~~

## Structure utile

- app/components/ma-facture-app.tsx : interface et interactions
- app/api : routes de données, logo et factures
- lib/server-data.ts : isolation des entreprises, initialisation et validation
- db/schema.ts : modèle relationnel
- drizzle : migrations SQL
- app/globals.css : système visuel responsive
- PROMPT_MAITRE_MA_FACTURE.md : cahier d’exécution complet pour les IA

## Données et sécurité

Chaque requête est rattachée à l’adresse du propriétaire fournie par l’environnement d’exécution. Toutes les lectures et écritures métiers sont filtrées par company_id. Les fichiers sont limités à 4 Mo et aux formats d’image autorisés. Les montants sont recalculés côté serveur avant enregistrement.

Pour une commercialisation publique, il faudra brancher un fournisseur d’identité public, ajouter les rôles et invitations, activer la facturation des abonnements, réaliser un audit de sécurité, puis valider les exigences fiscales pays par pays.

## Déploiement

Le projet est prêt pour un environnement compatible Cloudflare Workers avec une base D1 liée sous le nom DB et un bucket R2 lié sous le nom BUCKET. Ne placez jamais de clé secrète dans le code source.

## Limite réglementaire

Le MVP ne doit pas être présenté comme certifié ou homologué par une administration fiscale sans validation écrite de l’autorité compétente. Les mentions obligatoires, taux, mécanismes de facture électronique et règles d’archivage doivent être configurés pour chaque pays.
