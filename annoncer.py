"""Envoie un message du bot à toutes les personnes autorisées (ALLOWED_CHAT_IDS),
avec le bouton « 📋 Suivi des annonces ». Utilisé par le workflow « Message aux utilisateurs ».

    MESSAGE="Bonjour !" python annoncer.py
"""

import asyncio
import os

from telegram import Bot

from bot import ALLOWED_IDS, TELEGRAM_TOKEN, clavier_suivi


async def main() -> None:
    texte = os.environ.get("MESSAGE", "").strip()
    if not texte or not ALLOWED_IDS:
        print("Rien à envoyer (message vide ou personne autorisée).")
        return
    async with Bot(TELEGRAM_TOKEN) as bot:
        for chat_id in ALLOWED_IDS:
            await bot.send_message(chat_id, texte, reply_markup=clavier_suivi(),
                                   disable_web_page_preview=False)
    print(f"Message envoyé à {len(ALLOWED_IDS)} personne(s).")


if __name__ == "__main__":
    asyncio.run(main())
