# 🤖 Guide Complet — Bot Discord RedBlock

> Aucune expérience requise. Suis chaque étape dans l'ordre !

---

## 📁 Structure de ton dossier

Avant de commencer, ton dossier `Bot RedBlock` doit contenir :

```
Bot RedBlock/
├── bot.py              ← Le code du bot
├── requirements.txt    ← Les bibliothèques Python à installer
├── .env.example        ← Modèle pour ton fichier de config
├── .env                ← TON fichier de config (à créer, voir étape 2)
├── logo.png            ← LE LOGO du serveur (à placer ici manuellement !)
└── GUIDE_COMPLET.md    ← Ce guide
```

> ⚠️ **ACTION REQUISE** : Place ton fichier `logo.png` (le logo de RedBlock) dans ce dossier.
> Le nom doit être exactement `logo.png` (tout en minuscule).

---

## 🛠️ ÉTAPE 1 — Installer Python

1. Va sur **https://www.python.org/downloads/**
2. Télécharge la dernière version (Python 3.11 ou 3.12)
3. Lance l'installateur
4. **IMPORTANT** : Coche la case **"Add Python to PATH"** avant de cliquer sur Install
5. Clique sur **"Install Now"**

Pour vérifier que Python est bien installé, ouvre le **Command Prompt** (CMD) et tape :
```
python --version
```
Tu devrais voir quelque chose comme `Python 3.12.x`. ✅

---

## 🔑 ÉTAPE 2 — Créer l'application sur le Discord Developer Portal

### 2.1 — Créer l'application

1. Va sur **https://discord.com/developers/applications**
2. Connecte-toi avec ton compte Discord
3. Clique sur le bouton **"New Application"** (en haut à droite)
4. Donne-lui le nom : `RedBlock Bot`
5. Accepte les conditions et clique sur **"Create"**

### 2.2 — Configurer le Bot

1. Dans le menu gauche, clique sur **"Bot"**
2. Clique sur **"Add Bot"** → confirme avec **"Yes, do it!"**
3. Sous "Username", tu peux changer le nom du bot si tu veux
4. **TRÈS IMPORTANT** — Active ces 3 options dans la section **"Privileged Gateway Intents"** :
   - ✅ **PRESENCE INTENT**
   - ✅ **SERVER MEMBERS INTENT**  ← obligatoire pour les messages de bienvenue
   - ✅ **MESSAGE CONTENT INTENT** ← obligatoire pour les commandes !clear
5. Clique sur **"Save Changes"**

### 2.3 — Récupérer le Token

1. Toujours dans la page **"Bot"**
2. Clique sur **"Reset Token"** → confirme
3. Le token s'affiche (une longue chaîne de lettres/chiffres)
4. **Copie-le immédiatement** (il ne s'affiche qu'une seule fois !)
5. **⚠️ NE PARTAGE JAMAIS CE TOKEN — c'est le mot de passe de ton bot**

### 2.4 — Créer le fichier .env

1. Dans ton dossier `Bot RedBlock`, crée un nouveau fichier texte
2. Renomme-le exactement `.env` (avec le point, sans extension .txt)
   - Sur Windows : active "Afficher les extensions de fichiers" dans l'explorateur si besoin
3. Ouvre-le et colle exactement ceci :
```
DISCORD_TOKEN=COLLE_TON_TOKEN_ICI
```
4. Remplace `COLLE_TON_TOKEN_ICI` par ton vrai token (sans guillemets)
5. Sauvegarde le fichier

Exemple de ce que ça doit ressembler (avec un faux token) :
```
DISCORD_TOKEN=MTIzNDU2Nzg5MDEyMzQ1Njc4.GhIjKl.AbCdEfGhIjKlMnOpQrStUvWxYz
```

---

## 📨 ÉTAPE 3 — Générer le lien d'invitation du bot

1. Retourne sur **https://discord.com/developers/applications**
2. Clique sur ton application `RedBlock Bot`
3. Dans le menu gauche, clique sur **"OAuth2"** → **"URL Generator"**
4. Dans la section **"Scopes"**, coche :
   - ✅ `bot`
   - ✅ `applications.commands`
5. Dans la section **"Bot Permissions"** qui apparaît en dessous, coche :
   - ✅ **Send Messages**
   - ✅ **Embed Links**
   - ✅ **Attach Files**
   - ✅ **Read Message History**
   - ✅ **Manage Messages** (pour le !clear)
   - ✅ **View Channels**
6. Tout en bas, copie l'URL générée
7. Ouvre ce lien dans ton navigateur
8. Sélectionne ton serveur **RedBlock** et clique sur **"Autoriser"**

Le bot est maintenant sur ton serveur ! (Il apparaît hors ligne pour l'instant)

---

## 💻 ÉTAPE 4 — Installer les dépendances et lancer le bot

### 4.1 — Ouvrir un terminal dans le bon dossier

1. Ouvre l'**Explorateur de fichiers** et navigue jusqu'au dossier `Bot RedBlock`
2. Clique dans la **barre d'adresse** du dossier (en haut)
3. Tape `cmd` et appuie sur **Entrée**
   → Un terminal s'ouvre directement dans ton dossier ✅

### 4.2 — Installer les bibliothèques

Dans le terminal, tape cette commande et appuie sur Entrée :
```
pip install -r requirements.txt
```
Tu verras des textes défiler — c'est normal, Python installe les bibliothèques. Attends la fin.

### 4.3 — Lancer le bot

Dans le même terminal, tape :
```
python bot.py
```

Si tout est correct, tu verras :
```
🚀 Démarrage du bot RedBlock...
✅ Bot connecté en tant que : RedBlock Bot#XXXX (ID: ...)
   Serveurs connectés : 1
   Rotation du statut démarrée (toutes les 5 min)
```

Ton bot est maintenant **en ligne** sur Discord ! 🎉

---

## ☁️ ÉTAPE 5 — Héberger le bot 24h/24 gratuitement

> Sans hébergement, le bot s'arrête quand tu fermes ton PC.
> Voici la solution gratuite recommandée.

### Option recommandée : **Render.com** (gratuit, simple)

#### Prérequis : Avoir un compte GitHub

1. Crée un compte gratuit sur **https://github.com**
2. Crée un **nouveau dépôt** (repository) public nommé `redblock-bot`
3. Upload tes fichiers : `bot.py`, `requirements.txt`, `logo.png`
   - **⚠️ NE METS PAS le fichier `.env` sur GitHub !** (ton token resterait secret)

#### Déployer sur Render

1. Va sur **https://render.com** et crée un compte gratuit
2. Clique sur **"New +"** → **"Web Service"**
3. Connecte ton compte GitHub et sélectionne ton dépôt `redblock-bot`
4. Configure le service :
   - **Name** : `redblock-bot`
   - **Runtime** : `Python`
   - **Build Command** : `pip install -r requirements.txt`
   - **Start Command** : `python bot.py`
5. Clique sur **"Advanced"** pour ajouter une variable d'environnement :
   - Clique **"Add Environment Variable"**
   - **Key** : `DISCORD_TOKEN`
   - **Value** : colle ton token Discord
6. Clique sur **"Create Web Service"**

Render va builder et lancer ton bot automatiquement. ✅
Le bot restera en ligne 24h/24, même quand ton PC est éteint !

#### ⚠️ Note sur le plan gratuit de Render

Le plan gratuit (Free) peut mettre le service en veille après 15 minutes d'inactivité.
Pour éviter ça, tu as deux options :
- **Upgrade** vers le plan Starter (7$/mois) — recommandé pour un usage sérieux
- Utiliser un service de "ping" gratuit comme **UptimeRobot** (https://uptimerobot.com) pour garder le service éveillé

---

## 🧪 ÉTAPE 6 — Tester le bot

1. **Message de bienvenue** : Fais rejoindre un compte test à ton serveur → le message doit apparaître dans le salon configuré
2. **Commande !clear** : Dans n'importe quel salon, tape `!clear 5` → 5 messages doivent être supprimés (tu dois avoir les permissions "Gérer les messages")
3. **Statut** : Regarde le statut du bot dans la liste des membres → il doit afficher "Joue à Shoot les cops à Los Santos" (ou un des autres messages)

---

## ❓ Problèmes fréquents

| Problème | Cause probable | Solution |
|---|---|---|
| `Token introuvable` | Fichier `.env` mal nommé ou mal placé | Vérifie que le fichier s'appelle bien `.env` (pas `.env.txt`) |
| Message de bienvenue pas envoyé | Mauvais ID de salon ou permissions manquantes | Vérifie l'ID du salon et les permissions du bot |
| `!clear` ne fonctionne pas | L'utilisateur n'a pas les permissions | Assure-toi d'avoir le rôle "Gérer les messages" |
| Logo pas affiché | `logo.png` absent ou mal nommé | Vérifie que le fichier est bien `logo.png` dans le même dossier |
| Bot hors ligne après fermeture du PC | Pas d'hébergement cloud | Suis l'étape 5 pour héberger sur Render |

---

## 📞 Besoin d'aide ?

Si tu bloques à une étape, reviens vers moi en me précisant :
- L'étape où tu es bloqué
- Le message d'erreur exact (copie-colle le depuis le terminal)

Je suis là pour t'aider ! 🔴
