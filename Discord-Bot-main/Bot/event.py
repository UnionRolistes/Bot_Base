
import os
from urllib.parse import quote

import discord

BOT_PREFIX = "$"
PREZ_BASE_URL = os.getenv('PREZ_BASE_URL', 'http://presentation.unionrolistes.fr/').rstrip('/')
PREZ_WEBHOOK = os.getenv('PREZ_WEBHOOK', '').strip()


help_data = {
    "About":
        {
            "cmd_0":
                {
                    "cmd": "credit",
                    "help": "Affiche les crédits"
                },
            "cmd_1":
                {
                    "cmd": "version",
                    "help": "Affiche les numéros de version"
                },
        },
    "General":
        {
            "cmd_0":
                {
                    "cmd": "cancel",
                    "help": "Annule l'action en cours"
                },
            "cmd_1":
                {
                    "cmd": "done",
                    "help": "Confirme l'action en cours"
                },
            "cmd_2":
                {
                    "cmd": "edit",
                    "help": "Édite un message"
                },
            "cmd_3":
                {
                    "cmd": "lang",
                    "help": "Change la langue de l'utilisateur"
                },
        },
    "Planning":
        {
            "cmd_0":
                {
                    "cmd": "cal",
                    "help": "Permet d'accéder au calendrier"
                },
            "cmd_1":
                {
                    "cmd": "jdr",
                    "help": "Envoie un lien pour créer une partie"
                },
            "cmd_2":
                {
                    "cmd": "site",
                    "help": "Permet d'accéder au calendrier"
                },
        },
    "Presentation":
        {
            "cmd_0":
                {
                    "cmd": "prez",
                    "help": "Envoie un lien pour se présenter"
                },
        },
    "No Category":
        {
            "cmd_0":
                {
                    "cmd": "help",
                    "help": "Affiche ce message"
                },
        }
}


def GetMaxStrSizeInArray(array: dict, callback=None):
    _size = 0
    for cmd in array:
        _r = callback(cmd)
        if _r > _size:
            _size = _r
    return _size


async def on_message(event, *args):
    if event.content.startswith('hi'):
        await event.channel.send(f'Hello! Mis a jour : {args}')


async def on_prez(event):
    if not PREZ_WEBHOOK:
        await event.author.send(
            "Webhook de présentation non configuré. "
            "Définissez la variable d'environnement PREZ_WEBHOOK (demandée à l'installation)."
        )
        return

    prez_url = f"{PREZ_BASE_URL}/?webhook={quote(PREZ_WEBHOOK, safe='')}"
    embed = discord.Embed(
        url=prez_url,
        description="⬆️ Here is the link to create your presentation.", title="Union Roliste - Presentation",
        color=0x0CC1EE)
    embed.set_author(name=event.author.display_name, icon_url=event.author.avatar_url)

    # DATA = ["**:pen_ballpoint:  Nom\n**", "**:pen_ballpoint:  Prenom\n**", ":round_pushpin:  **Address\n**",
    #         ":telephone:   **N° Telephone\n**", ":postbox: **Code postal\n**",
    #         "**:computer:  Support (Windows / Linux / Mac)\n**", "**Expérience en programmation\n**"]
    # La variable n'est jamais utilisée. Ceci dit, je la laisse en commentaire, au cas où un futur dev l'utiliserait.

    embed.add_field(name="**\n**", value="**───────────────────────────────**", inline=False)

    embed.set_footer(text="Union Roliste dev presentation.",
                     icon_url="https://avatars.githubusercontent.com/u/62179928?s=200&v=4")

    embed.set_thumbnail(url="https://avatars.githubusercontent.com/u/62179928?s=200&v=4")

    await event.author.send(embed=embed)  # envoie un message de presentation privée à l'auteur qui a fait a commandes


async def on_help(event):
    embed = discord.Embed(title="Assistance UR-Bot", color=0x000000)
    embed.set_author(name="Union des Rôlistes",
                     icon_url="https://cdn.discordapp.com/avatars/1040275175687606372/33d5a8782c1d658caeeae59799e722b0.webp?size=32")
    embed.set_footer(text="Soutenez le JDR, Soutenez l'UR !")
    embed.set_thumbnail(
        url="https://avatars.githubusercontent.com/u/62179928?s=200&v=4")  # Initialiser le logo de l'UR en haut à droite

    first_category = True  # Voir le bloc if/else pour comprendre
    for category, commands in help_data.items():
        # Si l'écriture de l'embed n'en est pas à sa première catégorie (About, General, Présentation, etc.), alors :
        if not first_category:
            # Ajouter une ligne qui sépare les catégories entre-elles.
            embed.add_field(name="", value="**─ ─ ─ ─ ─**")
        # Si ce n'est pas le cas, alors ne pas écrire de séparateur (meilleur rendu) :
        else:
            first_category = False

        command_list = ""
        for cmd in commands.values():
            command_list += f"`{cmd['cmd']}` : {cmd['help']}\n"
        embed.add_field(name=category, value=command_list, inline=False)

        embed.add_field(name="",
                        value="**─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─**\n\nEntrez **$help <commande>** pour plus "
                              "d'informations concernant la commande renseignée.")

    await event.channel.send(embed=embed)
