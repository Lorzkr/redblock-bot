# ============================================================
#  Bot Discord - RedBlock
#  Technologie : discord.py 2.x (Python)
#  Auteur : Généré avec l'aide de Claude (Anthropic)
# ============================================================

import discord
from discord.ext import commands, tasks
import os
import random
import time
from collections import defaultdict
from dotenv import load_dotenv

# --- Chargement du token depuis le fichier .env ---
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# ============================================================
#  CONFIGURATION — Modifie ces valeurs si besoin
# ============================================================

# ID du salon où envoyer les messages de bienvenue
WELCOME_CHANNEL_ID = 1488850840205787338

# Chemin vers le logo du serveur (place logo.png dans le même dossier que bot.py)
LOGO_PATH = "logo.png.png"

# Messages de statut qui se changent en rotation
STATUS_MESSAGES = [
    "Shoot les cops à Los Santos",
    "Traîne dans le HOOD",
    "Surveille que les petits ne fassent pas n'imp",
]

# Intervalle de rotation du statut (en secondes). 300 = 5 minutes
STATUS_INTERVAL = 300

# ============================================================
#  AUTO-MODÉRATION — CONFIG
# ============================================================

# IDs des rôles qui ont le DROIT d'insulter (exemptés du filtre)
ROLES_AUTORISES_INSULTES = [
    1488866653952409651,
    1488866959272444058,
    1488867479626449047,
]

# Liste des insultes à détecter (ajoute / retire des mots selon tes besoins)
# Les mots sont vérifiés en minuscule et sans accents pour éviter les contournements
INSULTES = [
    # Insultes courantes
    "connard", "connasse", "fdp", "fils de pute", "pute", "salope",
    "enculé", "encule", "ta gueule", "tg", "batard", "bâtard",
    "pd", "ntm", "nique ta mere", "nique ta mère", "va te faire",
    "gros con", "idiot", "imbecile", "imbécile", "abruti",
    "bouffon", "tocard", "trouduc", "clochard", "degage", "dégage",
    "ferme ta gueule", "va niquer", "nique", "trou du cul",
    "merde", "putain",  # Optionnel — commente ces 2 lignes si trop strict
    # Ajoute ici tes propres mots à filtrer
]

# --- CONFIG ANTI-SPAM ---
# Nombre max de messages autorisés dans la fenêtre de temps
SPAM_MAX_MESSAGES = 5
# Fenêtre de temps en secondes (5 messages en 5 secondes = spam)
SPAM_FENETRE_SECONDES = 5

# ============================================================
#  INITIALISATION DU BOT
# ============================================================

# Intents : permissions que le bot demande à Discord
intents = discord.Intents.default()
intents.members = True          # Nécessaire pour détecter les nouveaux membres
intents.message_content = True  # Nécessaire pour lire les commandes et le contenu

# Préfixe de commande : le bot répondra aux messages qui commencent par "!"
bot = commands.Bot(command_prefix="!", intents=intents)

# Dictionnaire pour suivre l'historique des messages par utilisateur (anti-spam)
# Structure : { user_id: [timestamp1, timestamp2, ...] }
spam_tracker = defaultdict(list)

# ============================================================
#  FONCTIONS UTILITAIRES
# ============================================================

def normaliser(texte: str) -> str:
    """
    Met le texte en minuscule et remplace les caractères accentués
    pour éviter les contournements du filtre (ex: "éncülé" → "encule").
    """
    texte = texte.lower()
    remplacements = {
        "é": "e", "è": "e", "ê": "e", "ë": "e",
        "à": "a", "â": "a", "ä": "a",
        "ù": "u", "û": "u", "ü": "u",
        "î": "i", "ï": "i",
        "ô": "o", "ö": "o",
        "ç": "c",
    }
    for accent, lettre in remplacements.items():
        texte = texte.replace(accent, lettre)
    return texte

def membre_est_autorise(member: discord.Member) -> bool:
    """
    Retourne True si le membre possède un des rôles autorisés à insulter.
    """
    role_ids = [role.id for role in member.roles]
    return any(rid in role_ids for rid in ROLES_AUTORISES_INSULTES)

def contient_insulte(texte: str) -> bool:
    """
    Retourne True si le texte contient une insulte de la liste.
    Utilise la normalisation pour détecter les variantes avec accents/majuscules.
    """
    texte_normalise = normaliser(texte)
    for insulte in INSULTES:
        if normaliser(insulte) in texte_normalise:
            return True
    return False

def est_en_spam(user_id: int) -> bool:
    """
    Retourne True si l'utilisateur a envoyé trop de messages récemment.
    Nettoie automatiquement les anciens timestamps.
    """
    maintenant = time.time()
    # Garde seulement les messages dans la fenêtre de temps
    spam_tracker[user_id] = [
        t for t in spam_tracker[user_id]
        if maintenant - t < SPAM_FENETRE_SECONDES
    ]
    # Ajoute le timestamp actuel
    spam_tracker[user_id].append(maintenant)
    # Spam si trop de messages dans la fenêtre
    return len(spam_tracker[user_id]) > SPAM_MAX_MESSAGES

# ============================================================
#  TÂCHE EN ARRIÈRE-PLAN : Rotation du statut
# ============================================================

@tasks.loop(seconds=STATUS_INTERVAL)
async def rotate_status():
    """Change le statut du bot toutes les STATUS_INTERVAL secondes."""
    activity_name = random.choice(STATUS_MESSAGES)
    activity = discord.Game(name=activity_name)
    await bot.change_presence(status=discord.Status.online, activity=activity)
    print(f"[Statut] Changé en : Joue à {activity_name}")

# ============================================================
#  ÉVÉNEMENT : Bot prêt
# ============================================================

@bot.event
async def on_ready():
    """Appelé quand le bot est connecté et prêt à fonctionner."""
    print(f"✅ Bot connecté en tant que : {bot.user} (ID: {bot.user.id})")
    print(f"   Serveurs connectés : {len(bot.guilds)}")
    rotate_status.start()
    print(f"   Rotation du statut démarrée (toutes les {STATUS_INTERVAL // 60} min)")

# ============================================================
#  ÉVÉNEMENT : Nouveau membre
# ============================================================

@bot.event
async def on_member_join(member: discord.Member):
    """Appelé automatiquement quand un nouveau membre rejoint le serveur."""
    channel = bot.get_channel(WELCOME_CHANNEL_ID)

    if channel is None:
        print(f"⚠️  Salon de bienvenue introuvable (ID: {WELCOME_CHANNEL_ID}).")
        return

    embed = discord.Embed(
        description=(
            f"**Bienvenue chez les RedBlock, {member.mention} !**\n\n"
            "Mets ton **Nom + Prénom RP**. 🎮\n"
            "Tu as accès aux **tickets** ou au **vocal** pour parler chill avec nous."
        ),
        color=discord.Color.red()
    )
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.set_footer(text="RedBlock — Bienvenue dans la team 🔴")

    logo_file = None
    if os.path.exists(LOGO_PATH):
        logo_file = discord.File(LOGO_PATH, filename="logo.png")
        embed.set_image(url="attachment://logo.png")
    else:
        print(f"⚠️  Logo introuvable à : {LOGO_PATH}.")

    try:
        if logo_file:
            await channel.send(content=member.mention, embed=embed, file=logo_file)
        else:
            await channel.send(content=member.mention, embed=embed)
        print(f"✅ Message de bienvenue envoyé pour {member.name}")
    except discord.Forbidden:
        print(f"❌ Permission refusée dans #{channel.name}")

# ============================================================
#  ÉVÉNEMENT : Message reçu — AUTO-MODÉRATION
# ============================================================

@bot.event
async def on_message(message: discord.Message):
    """
    Événement central : appelé à chaque message.
    Gère l'anti-insulte, l'anti-spam, ET les commandes (!clear, etc.)
    """

    # Ignore les messages du bot lui-même
    if message.author.bot:
        return

    # ── ANTI-INSULTE ──────────────────────────────────────────
    # Vérifie seulement si le membre n'est PAS dans les rôles autorisés
    if not membre_est_autorise(message.author):
        if contient_insulte(message.content):
            try:
                await message.delete()
                await message.channel.send(
                    f"{message.author.mention} Je t'ai supprimé ton message bg n'insulte pas 🚫",
                    delete_after=10  # Ce message de sanction disparaît après 10 secondes
                )
                print(f"[Anti-Insulte] Message supprimé de {message.author} dans #{message.channel.name}")
            except discord.Forbidden:
                print(f"❌ Pas la permission de supprimer dans #{message.channel.name}")
            return  # On arrête là, pas besoin de traiter le reste

    # ── ANTI-SPAM ─────────────────────────────────────────────
    # Le filtre anti-spam s'applique à TOUT LE MONDE (même les rôles autorisés)
    # Retire cette condition si tu veux exempter les rôles autorisés du spam aussi
    if est_en_spam(message.author.id):
        try:
            await message.delete()
            await message.channel.send(
                f"{message.author.mention} Arrête de spam ça va très mal ce passer ⚠️",
                delete_after=10
            )
            print(f"[Anti-Spam] Spam détecté de {message.author} dans #{message.channel.name}")
        except discord.Forbidden:
            print(f"❌ Pas la permission de supprimer dans #{message.channel.name}")
        return

    # ── TRAITEMENT DES COMMANDES ──────────────────────────────
    # IMPORTANT : cette ligne est obligatoire pour que !clear etc. fonctionnent
    # quand on utilise on_message() manuellement
    await bot.process_commands(message)

# ============================================================
#  COMMANDE : !clear
# ============================================================

@bot.command(name="clear")
@commands.has_permissions(manage_messages=True)
async def clear(ctx: commands.Context, amount: int):
    """
    Supprime X messages dans le salon actuel.
    Utilisation : !clear 10
    Permissions requises : Gérer les messages
    """
    if amount <= 0:
        await ctx.send("❌ Indique un nombre positif. Ex : `!clear 10`", delete_after=5)
        return
    if amount > 100:
        await ctx.send("❌ Maximum 100 messages à la fois.", delete_after=5)
        return

    deleted = await ctx.channel.purge(limit=amount + 1)
    await ctx.send(
        f"🗑️ **{len(deleted) - 1}** message(s) supprimé(s) par {ctx.author.mention}.",
        delete_after=5
    )
    print(f"[Clear] {ctx.author} a supprimé {len(deleted) - 1} messages dans #{ctx.channel.name}")

@clear.error
async def clear_error(ctx: commands.Context, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ Tu n'as pas la permission d'utiliser cette commande.", delete_after=5)
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("❌ Utilisation : `!clear [nombre]`. Ex : `!clear 10`", delete_after=5)
    elif isinstance(error, commands.BadArgument):
        await ctx.send("❌ Indique un **nombre entier**. Ex : `!clear 10`", delete_after=5)
    else:
        await ctx.send(f"❌ Erreur inattendue : {error}", delete_after=5)

# ============================================================
#  LANCEMENT DU BOT
# ============================================================

if __name__ == "__main__":
    if not TOKEN:
        print("❌ ERREUR : Token Discord introuvable !")
        print("   Crée un fichier .env avec : DISCORD_TOKEN=ton_token_ici")
    else:
        print("🚀 Démarrage du bot RedBlock...")
        bot.run(TOKEN)
