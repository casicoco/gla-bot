"""Applique les changements envoyés par la page de suivi depuis un navigateur
(workflow « Modifier le suivi ») : intérêt, archive, note, et liens proposés.

    CHANGEMENTS='{"changements": [{"id": 3, "archivee": true}], "liens": []}' python modifier.py
"""

import asyncio
import json
import os

from telegram import Bot

import attente
import suivi
from bot import ALLOWED_IDS, PAGE_SUIVI, TELEGRAM_TOKEN, changement_prix, contenu_des_liens, traiter
from lecteur import trouver_liens


async def main() -> None:
    try:
        donnees = json.loads(os.environ.get("CHANGEMENTS") or "{}")
    except ValueError:
        print("Changements illisibles.")
        return
    if not isinstance(donnees, dict):
        return
    changements = donnees.get("changements") if isinstance(donnees.get("changements"), list) else []
    liens = [l for l in (donnees.get("liens") or []) if isinstance(l, str) and l.startswith(("http://", "https://"))][:5]
    # Textes d'annonces collés (souvent copiés par Claude dans Chrome depuis mobile.de).
    textes = [t[:18000] for t in (donnees.get("textes") or []) if isinstance(t, str) and len(t.strip()) > 200][:3]

    n = await suivi.modifier(changements) if changements else 0
    print(f"{n} changement(s) enregistré(s).")
    if not liens and not textes:
        return

    suivi.synchroniser()
    connus = {suivi._cle_url(a.get("url", "")): a for a in suivi.charger() if a.get("url")}
    chat = next(iter(ALLOWED_IDS), 0)
    lignes = []
    async with Bot(TELEGRAM_TOKEN) as bot:
        for url in liens:
            deja = connus.get(suivi._cle_url(url))
            if deja:
                lignes.append(f"• Déjà suivie : n°{deja['id']}, {deja['titre']} ({deja['decision']})")
                continue
            content, bloques = await contenu_des_liens([url])
            if bloques:
                await attente.ajouter(chat, url, url)
                lignes.append(f"• ⏳ Site bloqué, lien mis en attente : {url[:80]}")
                continue
            content.append({"type": "text", "text": f"Annonce proposée depuis la page de suivi : {url}"})
            res = await traiter(bot, chat, content, source=url, envoyer_rapport=False, annoncer=False)
            f = res["fiche"]
            if f:
                prix = f"{f['prix']:,} €".replace(",", " ") if f.get("prix") else "prix ?"
                lignes.append(f"• n°{f['id']} {f['decision']} : {f['titre']}, {f.get('annee') or '?'}, {prix}\n  {f['raison']}")
            else:
                lignes.append(f"• ⚠️ Analyse impossible : {url[:80]}")
        for texte in textes:
            url = (trouver_liens(texte) or [""])[0]
            deja = connus.get(suivi._cle_url(url)) if url else None
            content = [{"type": "text", "text": "Texte complet de l'annonce, copié depuis la page :\n\n" + texte}]
            res = await traiter(bot, chat, content, source=texte[:3000], envoyer_rapport=False, annoncer=False)
            f = res["fiche"]
            if f:
                prix = f"{f['prix']:,} €".replace(",", " ") if f.get("prix") else "prix ?"
                etat = "mise à jour" if deja else "ajoutée"
                lignes.append(f"• n°{f['id']} ({etat}) {f['decision']} : {f['titre']}, {f.get('annee') or '?'}, {prix}"
                              f"{changement_prix(f)}\n  {f['raison']}")
                if f["decision"] == "À écarter" and not deja:
                    await suivi.modifier([{"id": f["id"], "archivee": True, "note": "Écartée automatiquement à l'analyse."}])
            else:
                lignes.append("• ⚠️ Analyse impossible d'un texte collé.")
            if url:  # le lien n'attend plus d'être lu
                async with suivi.verrou:
                    suivi.synchroniser()
                    reste = [l for l in attente.charger() if suivi._cle_url(l["url"]) != suivi._cle_url(url)]
                    if len(reste) != len(attente.charger()):
                        attente.sauver(reste, "Lien en attente traité depuis la page")
        message = "📋 Annonces proposées depuis la page de suivi :\n\n" + "\n\n".join(lignes)
        if PAGE_SUIVI:
            message += f"\n\nTableau de suivi : {PAGE_SUIVI}"
        print(message)
        for chat_id in ALLOWED_IDS:
            for i in range(0, len(message), 4000):
                await bot.send_message(chat_id, message[i : i + 4000])


if __name__ == "__main__":
    asyncio.run(main())
