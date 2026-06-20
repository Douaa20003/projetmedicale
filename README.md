#  Orientation Clinique MedAI

**MedAI** est un projet académique de simulation d'un flux de travail (workflow) clinique complet, orchestré par de multiples agents utilisant l'Intelligence Artificielle. Ce projet fournit une application web interactive construite avec **Streamlit**, qui intègre une approche agentique (LangGraph/LangChain) pour guider un "patient" et un "médecin" à travers le processus normalisé d'un pré-diagnostic et d'une orientation clinique.

##  Fonctionnalités Principales (Le Workflow)

Le système modélise une prise en charge clinique intelligente découpée en cinq (5) grandes étapes successives :

1.  **Cas Initial :** 
   - Un formulaire permet de renseigner les informations démographiques du patient (Nom, Âge, Genre) ainsi que ses symptômes initiaux bruts. Ce module transite automatiquement à l'étape du diagnostic asynchrone dès la validation.

2. **Agent Diagnostique (Chatbot IA) :** 
   - Un module conversationnel interactif piloté par un agent IA spécialisé. L'agent pose des questions ciblées en temps réel pour affiner le tableau clinique et écarter les signaux d'alerte, dynamisant la phase de l'anamnèse en imitant un pré-entretien.

3.  **Synthèse Préliminaire :** 
   - Condensation et structuration automatique par l'IA de l'historique médical renseigné et des discussions de l'étape précédente. Il en ressort un historique des symptômes détaillé et une première évaluation des risques.

4. **Révision par le Médecin :** 
   - Interface (Tableau de bord) dédiée au superviseur clinique. Le médecin compare les données originelles du patient et l'analyse de l'IA, saisit l'avis de validation, modifie le plan de traitement ou l'orientation à suivre (Human in the loop - Validation humaine obligatoire).

5. **Rapport Final :** 
   - Assemblage et consolidation propre de l'intégralité du processus d'admission et de validation par le médecin dans un rapport clinique final structuré et exportable.

## Stack Technologique & Outils

*   **Front-end & UI :** `Streamlit` (Design moderne, responsif, icônes Material, et injection CSS native pour l'interface utilisateur)
*   **IA Agentique :** `LangChain` & `LangGraph` pour la gestion des dialogues et du raisonnement cognitif
*   **Agents Externes :** Connecteurs pour Modèles Contextuels (MCP)
*   ** api gemini 

##  Comment lancer le projet en local

1. À partir de la racine du projet, activez votre environnement virtuel python (généralement inclus dans `venv`) :
   ```bash
   source venv/bin/activate
   ```
2. Allez dans le répertoire applicatif où l'application Streamlit réside :
   ```bash
   cd streamlit_app
   ```
3. Installez le cas échéant les dépendances via le fichier texte :
   ```bash
   pip install -r requirements.txt
   ```
4. Exécutez l'application Streamlit :
   ```bash
   streamlit run Home.py
   ```
> Votre application s'ouvrira immédiatement dans votre navigateur par défaut via `http://localhost:8501`.

---

