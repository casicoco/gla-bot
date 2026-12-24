"""Cherche de nouvelles annonces depuis l'ordinateur de la maison.

Ouvre chaque recherche de recherches.txt avec Chrome (mobile.de accepte la connexion
de la maison), repère les annonces qui ne sont pas encore suivies, les analyse,
les ajoute au tableau de suivi, puis envoie UN message récapitulatif sur Telegram.

    python rechercher.py            # 10 nouvelles annonces au maximum
    python rechercher.py --max 20

Chaque annonce analysée coûte un appel à Claude : la limite évite les mauvaises surprises.
"""

import argparse
import asyncio
import re
from pathlib import Path

from telegram import Bot

import attente
import suivi
from bot import ALLOWED_IDS, PAGE_SUIVI, TELEGRAM_TOKEN, contenu_des_liens, traiter
import lecteur
from lecteur import liens_annonces

FICHIER_RECHERCHES = Path(__file__).parent / "recherches.txt"

# Couleurs autres que le blanc, telles qu'elles apparaissent dans les liens AutoScout24
# (« …-essence-gris-cat_… »). Une annonce dont le lien en contient une est ignorée sans
# analyse : le blanc est indispensable, inutile de payer une analyse.
AUTRES_COULEURS = {
    "gris", "noir", "rouge", "bleu", "argent", "vert", "marron", "beige", "jaune", "orange", "violet", "or", "bronze",
    "grau", "schwarz", "rot", "blau", "silber", "gruen", "grun", "braun", "gelb", "violett", "gold",
    "grey", "gray", "black", "red", "blue", "silver", "green", "brown", "yellow",
}


def couleur_exclue(url: str) -> bool:
    """True si le lien d'une annonce indique une couleur autre que le blanc, ou un moteur diesel ou hybride."""
    m = re.search(r"/(?:angebote|offres|annunci|ofertas|aanbod)/([^/?#]+)", url)
    if not m:
        return False
    mots = set(m.group(1).lower().split("-"))
    if mots & {"diesel", "hybride", "hybrid", "elektro", "electrique", "progressive", "style"}:
        return True  # ta maman veut un GLA 200 essence, finition AMG Line
    return bool(mots & AUTRES_COULEURS) and not mots & {"blanc", "weiss", "white", "polarweiss", "digitalweiss"}
ORDRE = {"À contacter": 0, "À étudier": 1, "À écarter": 2}


def charger_recherches() -> list[str]:
    lignes = FICHIER_RECHERCHES.read_text().splitlines() if FICHIER_RECHERCHES.exists() else []
    return [l.strip() for l in lignes if l.strip() and not l.strip().startswith("#")]


def recapitulatif(fiches: list[dict], bloques: int, restants: int, en_attente: int = 0) -> str:
    if not fiches and en_attente:
        texte = "🔎 Recherche du jour : pas de nouvelle annonce."
    elif not fiches:
        texte = "🔎 Recherche terminée : aucune nouvelle annonce."
    else:
        gardees = [f for f in fiches if f["decision"] != "À écarter"]
        texte = (f"🔎 Recherche du jour : {len(fiches)} nouvelle(s) annonce(s) analysée(s), "
                 f"{len(gardees)} intéressante(s).\n")
        if len(gardees) < len(fiches):
            texte += f"({len(fiches) - len(gardees)} écartée(s), rangée(s) dans les archives.)\n"
        for f in sorted(gardees, key=lambda f: (ORDRE.get(f["decision"], 9), f.get("prix") or 1e9)):
            prix = f"{f['prix']:,} €".replace(",", " ") if f.get("prix") else "prix ?"
            texte += f"\n• {f['decision']} : {f['titre']}, {f.get('annee') or '?'}, {prix}\n  {f['url']}"
    if bloques:
        texte += f"\n\n⚠️ {bloques} annonce(s) n'ont pas pu être ouvertes."
    if restants:
        texte += f"\n\n{restants} autre(s) annonce(s) trouvée(s), à analyser au prochain passage."
    if en_attente:
        texte += (f"\n\n⏳ Rappel : {en_attente} lien(s) mobile.de en attente. Pour les vérifier, utilise "
                  "Claude dans Chrome (prompt_chrome.md) puis colle le résultat ici.")
    if PAGE_SUIVI:
        texte += f"\n\nTableau de suivi : {PAGE_SUIVI}"
    return texte


async def lire_recherche(url: str) -> tuple[list[str], bool]:
    """Lit une page de résultats. Une adresse contenant {page} est lue page après page jusqu'à
    la dernière (Mercedes-Benz Occasions ne permet pas de trier par date : il faut tout lire)."""
    if "{page}" not in url:
        return await liens_annonces(url)
    liens: list[str] = []
    vues: set[str] = set()
    for n in range(1, 120):
        l, bloquee = await liens_annonces(url.replace("{page}", str(n)))
        if bloquee:
            return liens, n == 1
        nouvelles = set(lecteur.DERNIERES_VIGNETTES) - vues
        if not nouvelles:  # page vide, ou le site réaffiche des voitures déjà vues : c'est la fin
            break
        vues |= nouvelles
        liens += l
    print(f"   ({n - 1} pages lues : {url[:70]})")
    return liens, False


async def main(maximum: int) -> None:
    suivi.synchroniser()
    recherches = charger_recherches()
    if not recherches:
        print("Aucune recherche dans recherches.txt.")
        return

    connus = {suivi._cle_url(a.get("url", "")) for a in suivi.charger()}
    connus |= {suivi._cle_url(l["url"]) for l in attente.charger()}
    nouveaux: list[str] = []
    for r in recherches:
        try:
            liens, bloquee = await lire_recherche(r)
        except Exception as e:
            print(f"❌ Recherche impossible ({type(e).__name__}) : {r[:80]}")
            continue
        if bloquee:
            print(f"❌ Page de recherche bloquée : {r[:80]}")
            continue
        neufs, ecartees = [], 0
        for l in liens:
            if suivi._cle_url(l) in connus:
                continue
            connus.add(suivi._cle_url(l))
            if couleur_exclue(l):
                ecartees += 1
            else:
                neufs.append(l)
        print(f"🔎 {len(liens)} annonces trouvées, {len(neufs)} nouvelles à analyser, "
              f"{ecartees} ignorées (pas blanches, pas essence ou pas AMG Line) : {r[:80]}")
        nouveaux.extend(neufs)

    a_traiter, restants = nouveaux[:maximum], max(0, len(nouveaux) - maximum)
    fiches, bloques = [], 0
    chat = next(iter(ALLOWED_IDS), 0)
    async with Bot(TELEGRAM_TOKEN) as bot:
        for i, url in enumerate(a_traiter, 1):
            print(f"\n[{i}/{len(a_traiter)}] {url[:100]}")
            content, bloques_ici = await contenu_des_liens([url])
            if bloques_ici:
                bloques += 1
                print("   ❌ Annonce bloquée.")
                continue
            content.append({"type": "text", "text": f"Annonce trouvée par la recherche automatique : {url}"})
            res = await traiter(bot, chat, content, source=url, envoyer_rapport=False, annoncer=False)
            if res["fiche"]:
                fiches.append(res["fiche"])
                print(f"   ✅ {res['fiche']['decision']} : {res['fiche']['titre']}")
                if res["fiche"]["decision"] == "À écarter":
                    await suivi.modifier([{"id": res["fiche"]["id"], "archivee": True,
                                           "note": "Écartée automatiquement par la recherche du jour."}])
            else:
                print("   ⚠️ Analyse ou enregistrement impossible.")

        suivi.synchroniser()
        en_attente = len(attente.charger())
        message = recapitulatif(fiches, bloques, restants, en_attente)
        print("\n" + message)
        if not fiches and not bloques and not en_attente:
            return  # rien de neuf : pas de message
        for chat_id in ALLOWED_IDS:
            for i in range(0, len(message), 4000):
                await bot.send_message(chat_id, message[i : i + 4000])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max", type=int, default=10, help="nombre maximum de nouvelles annonces à analyser")
    asyncio.run(main(parser.parse_args().max))
