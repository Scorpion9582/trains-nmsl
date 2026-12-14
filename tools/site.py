#!/usr/bin/env python3
"""Génère le site Railly (docs/) : accueil, confidentialité, conditions, mentions légales.

    python3 tools/site.py

Modifier CONFIG puis relancer pour mettre à jour toutes les pages.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = {
    "publisher": "Scorpion9582",
    "email": "support.railly@gmail.com",  # adresse de contact publique
    "kofi": "https://ko-fi.com/railly75013",  # lien de soutien, ex. https://ko-fi.com/railly
    "updated": "11 décembre 2026",  # date des documents légaux
    "apk": "https://github.com/Scorpion9582/trains-nmsl/releases/latest/download/TrainsNMSL.apk",
    "repo": "https://github.com/Scorpion9582/trains-nmsl",
}

CSS = """
:root{color-scheme:dark;--bg:#0b0b16;--panel:#15152a;--ink:#f3f3ff;--mut:#a7abd4;--sig:#fcee0a;--cy:#00e5ff;--pk:#ff2a6d}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Barlow,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:"Barlow Condensed",Barlow,sans-serif;line-height:1.08;margin:0 0 .4em;text-wrap:balance}
a{color:var(--cy)}a:focus-visible,button:focus-visible{outline:3px solid var(--sig);outline-offset:2px}
.wrap{max-width:980px;margin:0 auto;padding:0 max(5vw,16px)}
header.top{background:#0d0d1a linear-gradient(transparent 39px,rgba(0,229,255,.12) 40px) 0 0/40px 40px,#0d0d1a;border-bottom:6px solid var(--pk);padding:22px 0}
header.top .wrap{display:flex;align-items:center;gap:14px}
header.top img{width:56px;height:56px;border-radius:12px}
header.top a{color:inherit;text-decoration:none;font:700 30px "Barlow Condensed",sans-serif;text-shadow:2px 0 var(--pk),-2px 0 var(--cy)}
header.top span{color:var(--mut);font-size:15px}
main{padding:36px 0 60px}
.doc h2{font-size:28px;margin-top:1.6em;color:var(--sig)}
.doc p,.doc li{max-width:72ch}
.doc .meta{color:var(--mut);font-size:15px}
.box{background:var(--panel);border:1px solid #2a2a4a;border-radius:14px;padding:18px 20px;margin:16px 0}
footer{border-top:1px solid #2a2a4a;padding:24px 0 40px;color:var(--mut);font-size:15px}
footer nav{display:flex;flex-wrap:wrap;gap:6px 18px;margin-bottom:8px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 22px;border-radius:10px;font-weight:700;text-decoration:none;border:2px solid var(--sig);color:var(--sig)}
.btn.pri{background:var(--sig);color:#0b0b16}
.hero{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:32px;align-items:center}
.hero h1{font-size:clamp(40px,7vw,64px)}.hero h1 b{color:var(--sig)}
.hero .lead{font-size:19px;color:#d6d8f5}
.cta{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 8px}
.shots{display:flex;gap:14px;justify-content:center;align-items:center}.shots img{width:48%;max-width:260px;border-radius:18px;border:2px solid #2a2a4a;box-shadow:0 10px 40px rgba(0,229,255,.12)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:14px}
.grid .box h3{font-size:22px;color:var(--cy)}
.toc{columns:2 240px;padding-left:20px}.doc h3{font-size:22px;color:var(--cy);margin-top:1.2em}.doc kbd{font:inherit;font-weight:600;background:#22223d;border:1px solid #3a3a60;border-radius:6px;padding:0 6px;white-space:nowrap}
.rel h2{color:var(--sig)}.rel .when{color:var(--mut);font-size:15px;font-weight:600;text-transform:uppercase;letter-spacing:.06em}
ol li{margin:4px 0}
@media(max-width:760px){.hero{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
"""

HEAD = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{pre}logo.png">
<link rel="apple-touch-icon" href="{pre}icon-180.png">
<link rel="manifest" href="{pre}manifest.webmanifest">
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700&family=Barlow:wght@400;600;700&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>
<header class="top"><div class="wrap"><img src="{pre}logo.png" alt=""><div><a href="./">Railly</a><br><span>Alliance Train Manager</span></div></div></header>
<main class="wrap">
"""


def contact(c):
    e = c["email"]
    return f'<a href="mailto:{escape(e)}">{escape(e)}</a>' if e else "adresse de contact communiquée prochainement"


LANGS = [("fr", "Français"), ("en", "English"), ("es", "Español"), ("de", "Deutsch"), ("it", "Italiano"), ("pt", "Português")]
TRANSLATED = ("index.html", "guide.html", "nouveautes.html")
UI_FR = dict(home="Accueil", guide="Guide", news="Nouveautés", privacy="Confidentialité", terms="Conditions d'utilisation", legal="Mentions légales",
             foot="Railly est un outil non officiel, sans lien avec Last War: Survival ni son éditeur.", support="Soutenir Railly")


def foot(c, lang="fr", pre="", here="index.html"):
    u = UI_FR if lang == "fr" else UI[lang]
    sup = f' · <a href="{escape(c["kofi"])}">{escape(u["support"])}</a>' if c["kofi"] else ""
    page_ = here if here in TRANSLATED else "index.html"
    switch = " · ".join(f'<a href="{pre}{"" if l == "fr" else l + "/"}{page_}" hreflang="{l}" lang="{l}"' + (' aria-current="page"' if l == lang else "") + f">{n}</a>" for l, n in LANGS)
    return f"""</main>
<footer><div class="wrap">
<nav><a href="./">{escape(u["home"])}</a><a href="guide.html">{escape(u["guide"])}</a><a href="nouveautes.html">{escape(u["news"])}</a><a href="{pre}confidentialite.html">{escape(u["privacy"])}</a><a href="{pre}conditions.html">{escape(u["terms"])}</a><a href="{pre}mentions-legales.html">{escape(u["legal"])}</a></nav>
<p>{switch}</p>
<p>© 2026 {escape(c["publisher"])} · {escape(u["foot"].rstrip("."))}{sup}.</p>
</div></footer>
</body>
</html>
"""


def page(c, title, desc, body, lang="fr", pre="", here="index.html"):
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{pre}{"" if l == "fr" else l + "/"}{here}">' for l, _ in LANGS) if here in TRANSLATED else ""
    return HEAD.format(title=escape(title), desc=escape(desc), css=CSS, lang=lang, pre=pre).replace("</head>", alt + "\n</head>", 1) + body + foot(c, lang, pre, here)


def page_lang(c, lang, kind):
    """Pages traduites, générées dans docs/<langue>/."""
    from site_texts import UI as U, CHANGES as CH, INDEX
    from site_guides import GUIDE
    u, pre = U[lang], "../"
    fill = lambda h: h.replace("[[APK]]", escape(c["apk"])).replace("[[PRE]]", pre).replace("[[CONTACT]]", contact(c))
    if kind == "index.html":
        return page(c, u["t_index"], u["d_index"], fill(INDEX[lang]), lang, pre, kind)
    if kind == "guide.html":
        return page(c, u["t_guide"], u["d_guide"], '<article class="doc">' + fill(GUIDE[lang]) + "</article>", lang, pre, kind)
    rel = "".join(f'<section class="box rel"><p class="when">{escape(d)}</p><ul>' + "".join(f"<li>{escape(i)}</li>" for i in items) + "</ul></section>" for d, items in CH[lang])
    return page(c, u["t_news"], u["d_news"], f'<article class="doc"><h1 style="font-size:44px">{escape(u["news_h"])}</h1><p class="meta">{escape(u["news_lead"])}</p>{rel}</article>', lang, pre, kind)


def index(c):
    return page(c, "Railly – Alliance Train Manager", "Organise la rotation des trains de ton alliance Last War : planning, absences, remplacements, messages et vignettes. Gratuit, sans compte.", f"""
<script>try{{if(!sessionStorage.getItem("railly-lang-redirect")){{sessionStorage.setItem("railly-lang-redirect","1");const l=(navigator.language||"fr").slice(0,2).toLowerCase();if(l!=="fr")location.replace((["en","es","de","it","pt"].includes(l)?l:"en")+"/")}}}}catch(e){{}}</script>
<section class="hero">
  <div>
    <h1>Les trains de ton alliance, <b>sans tableur</b>.</h1>
    <p class="lead">Railly organise chaque jour les 2 trains : 1 conducteur et 1 VIP chacun, en rotation jusqu'à ce que tout le monde soit passé. Absences, remplacements, message à coller dans le chat, vignette du jour : tout est prêt en un clic.</p>
    <div class="cta"><a class="btn pri" href="{escape(c['apk'])}">Télécharger pour Android</a><a class="btn" href="app/">Ouvrir la version web</a></div>
    <p class="meta" style="color:var(--mut);font-size:15px">Gratuit · Sans compte · Tes données restent sur ton téléphone · Outil non officiel pour Last War: Survival</p>
  </div>
  <div class="shots"><img src="capture-planning.png" alt="Planning du jour avec les deux trains"><img src="capture-vignette.png" alt="Vignette du jour à partager"></div>
</section>

<h2 style="font-size:34px;margin-top:48px">Ce que fait Railly</h2>
<div class="grid">
  <div class="box"><h3>Rotation automatique</h3><p>Importe ta liste de membres (CSV ou copier-coller), choisis la date de début : le planning du cycle complet est calculé, 4 personnes différentes chaque jour.</p></div>
  <div class="box"><h3>Absences et remplacements</h3><p>Un absent est sauté puis reprend sa place. Un joueur peut se faire remplacer, en échange de tours ou en remplacement simple, sans décaler les autres.</p></div>
  <div class="box"><h3>Messages et vignettes</h3><p>Copie le message du jour pour le chat d'alliance, ou enregistre la vignette du jour ou de la semaine dans ton album pour l'envoyer.</p></div>
  <div class="box"><h3>Rappels</h3><p>Une notification chaque jour (appli Android) avec les trains du jour. Calendriers .ics par membre en option.</p></div>
  <div class="box"><h3>À ton alliance</h3><p>Nom et logo de ton alliance, thèmes de saison (Noël, Halloween, été…), historique de chaque membre.</p></div>
  <div class="box"><h3>Respect de tes données</h3><p>Aucun compte, aucun identifiant du jeu, aucune collecte : la liste et le planning restent sur ton appareil. Sauvegarde .json pour changer de téléphone.</p></div>
</div>

<h2 style="font-size:34px;margin-top:48px" id="installer">Installer Railly</h2>
<div class="grid">
  <div class="box"><h3>Android (appli)</h3><ol>
    <li>Appuie sur <a href="{escape(c['apk'])}">Télécharger pour Android</a>.</li>
    <li>Ouvre le fichier <em>TrainsNMSL.apk</em> téléchargé.</li>
    <li>Autorise l'installation depuis cette source si Android le demande.</li>
    <li>Ouvre Railly, indique le nom de ton alliance, importe tes membres.</li></ol>
    <p class="meta" style="color:var(--mut);font-size:15px">L'appli se met à jour toute seule au lancement.</p></div>
  <div class="box"><h3>iPhone et iPad (version web)</h3><ol>
    <li>Ouvre <a href="app/">la version web</a> dans <strong>Safari</strong>.</li>
    <li>Touche <strong>Partager</strong> puis <strong>Sur l'écran d'accueil</strong>.</li>
    <li>Lance Railly depuis l'icône : elle s'utilise comme une appli.</li></ol>
    <p class="meta" style="color:var(--mut);font-size:15px">Important : lance-la toujours depuis l'icône, Safari peut effacer les données d'un site non ajouté à l'écran d'accueil. Fais une sauvegarde .json de temps en temps. Pas de notifications sur iPhone.</p></div>
  <div class="box"><h3>Ordinateur</h3><p>Ouvre <a href="app/">la version web</a> dans ton navigateur. Elle fonctionne aussi hors ligne une fois chargée.</p></div>
</div>

<p style="margin-top:20px">Besoin d'aide pour démarrer ? Lis le <a href="guide.html">guide d'utilisation</a>. Les dernières évolutions sont dans <a href="nouveautes.html">Nouveautés</a>.</p>

<h2 style="font-size:34px;margin-top:48px">Contact</h2>
<p>Un bug, une idée ? Utilise <strong>Réglages → À propos → Contact et signalement</strong> dans l'appli, ou écris à {contact(c)}.</p>
""")


def confidentialite(c):
    return page(c, "Politique de confidentialité – Railly", "Politique de confidentialité de l'application Railly.", f"""
<article class="doc">
<h1 style="font-size:46px">Politique de confidentialité</h1>
<p class="meta">Dernière mise à jour : {c['updated']}</p>

<div class="box"><strong>En résumé :</strong> Railly ne collecte aucune donnée personnelle. Aucun compte n'est nécessaire, l'appli ne se connecte pas à ton compte de jeu, et la liste de tes membres comme ton planning restent sur ton appareil. Nous ne vendons ni ne partageons aucune donnée.</div>

<h2>1. Responsable</h2>
<p>L'application Railly – Alliance Train Manager (« Railly ») est éditée par {escape(c['publisher'])}, développeur indépendant. Contact : {contact(c)}.</p>

<h2>2. Données que tu saisis</h2>
<p>Les pseudos des membres de ton alliance, leurs absences, le planning des trains, le nom et le logo de ton alliance ainsi que tes réglages sont enregistrés <strong>uniquement sur ton appareil</strong> (stockage local de l'application ou du navigateur). Ils ne nous sont jamais transmis. Tu peux les exporter (sauvegarde .json, CSV, calendriers) et les supprimer à tout moment (Réglages → Tout effacer, ou désinstallation de l'appli).</p>
<p>Ces informations concernent d'autres joueurs (leurs pseudos de jeu). Tu les utilises sous ta responsabilité, dans le seul but d'organiser ton alliance.</p>

<h2>3. Ce que nous ne collectons pas</h2>
<ul><li>Aucun compte, nom, adresse e-mail ou numéro de téléphone n'est demandé.</li>
<li>Aucun identifiant ni mot de passe du jeu n'est demandé ni stocké.</li>
<li>Aucune mesure d'audience, aucun traceur publicitaire, aucun cookie de suivi.</li>
<li>Aucune localisation, aucun accès aux contacts.</li></ul>

<h2>4. Connexions effectuées par l'application</h2>
<ul>
<li><strong>Mises à jour</strong> : l'application Android télécharge au lancement la dernière version de son contenu depuis GitHub (GitHub, Inc.). Comme pour toute connexion internet, ce service reçoit techniquement ton adresse IP. Aucune donnée de ton alliance n'est envoyée.</li>
<li><strong>Vérification de version</strong> : l'application Android consulte l'API publique de GitHub pour savoir si une nouvelle version de l'APK existe.</li>
<li><strong>Polices de caractères</strong> : l'affichage utilise des polices hébergées par Google Fonts (Google). Ton navigateur ou l'appli les télécharge depuis les serveurs de Google, qui reçoivent ton adresse IP. Sans connexion, des polices du système sont utilisées.</li>
<li><strong>Site et version web</strong> : hébergés par GitHub Pages (GitHub, Inc.), qui peut conserver des journaux techniques (adresse IP) pour la sécurité du service.</li>
</ul>
<p>Ces connexions reposent sur notre intérêt légitime à fournir une application fonctionnelle et à jour (article 6.1.f du RGPD).</p>

<h2>5. Notifications</h2>
<p>Les rappels sont programmés <strong>localement</strong> sur ton téléphone à partir de ton planning. Aucun serveur n'envoie de notification et aucun jeton de notification n'est collecté.</p>

<h2>6. Nous contacter</h2>
<p>Si tu nous écris (bouton « Contact et signalement » ou e-mail), nous recevons ton adresse e-mail, ton message et les informations techniques ajoutées automatiquement (versions de l'application, système, langue, nombre de membres, jamais leurs pseudos). Elles servent uniquement à te répondre et à corriger les problèmes, et sont supprimées au plus tard 12 mois après la fin de l'échange. Si tu utilises le formulaire en ligne, il est hébergé par Google Forms (Google).</p>

<h2>7. Soutien financier</h2>
<p>Le bouton « Soutenir Railly » ouvre une page externe (plateforme de dons). Les informations que tu y saisis sont traitées par cette plateforme selon sa propre politique de confidentialité. Railly n'y a pas accès, hormis le nom ou message que tu choisis de laisser.</p>

<h2>8. Publicité</h2>
<p>Railly n'affiche actuellement <strong>aucune publicité</strong>. Si des annonces devaient être ajoutées dans une version future, cette politique serait mise à jour avant leur activation et ton consentement serait demandé lorsque la loi l'exige.</p>

<h2>9. Enfants</h2>
<p>Railly ne collecte aucune donnée et ne s'adresse pas spécifiquement aux enfants. Utilise l'appli conformément à l'âge requis par le jeu.</p>

<h2>10. Tes droits</h2>
<p>Comme nous ne détenons aucune donnée te concernant (hors échanges par e-mail), tes données sont entièrement sous ton contrôle sur ton appareil. Pour toute question ou pour exercer tes droits d'accès, de rectification ou d'effacement sur nos échanges, écris à {contact(c)}. Tu peux aussi saisir la CNIL (www.cnil.fr).</p>

<h2>11. Modifications</h2>
<p>Cette politique peut évoluer. La date de mise à jour figure en haut de page ; en cas de changement important, il sera signalé dans l'application.</p>
</article>
""")


def conditions(c):
    return page(c, "Conditions d'utilisation – Railly", "Conditions d'utilisation de l'application Railly.", f"""
<article class="doc">
<h1 style="font-size:46px">Conditions d'utilisation</h1>
<p class="meta">Dernière mise à jour : {c['updated']}</p>

<h2>1. Objet</h2>
<p>Railly – Alliance Train Manager (« Railly ») est un outil gratuit qui aide les responsables d'alliance à organiser la rotation des trains dans le jeu Last War: Survival. En utilisant Railly, tu acceptes les présentes conditions.</p>

<h2>2. Outil non officiel</h2>
<p>Railly est développé par un joueur indépendant. Il n'est <strong>ni affilié, ni approuvé, ni soutenu</strong> par l'éditeur de Last War: Survival. « Last War: Survival » et les éléments du jeu appartiennent à leurs propriétaires respectifs. Railly n'interagit pas avec le jeu : il ne se connecte pas à ton compte et n'automatise aucune action dans le jeu.</p>

<h2>3. Gratuité et soutien</h2>
<p>Railly est gratuit. Un soutien financier volontaire est possible ; il ne donne droit à aucune contrepartie ni fonctionnalité supplémentaire, et n'est pas remboursable.</p>

<h2>4. Tes données et ta responsabilité</h2>
<p>Les informations saisies (pseudos, absences, planning) sont stockées sur ton appareil. Tu es responsable de leur exactitude, de leur usage dans le respect des autres joueurs, et de leurs sauvegardes. Une désinstallation, un changement de téléphone ou l'effacement des données du navigateur peut les supprimer : utilise la sauvegarde .json.</p>

<h2>5. Disponibilité et garanties</h2>
<p>Railly est fourni « en l'état », sans garantie de fonctionnement continu ou d'absence d'erreur. Le planning proposé est une aide : vérifie-le avant de le diffuser. L'éditeur ne pourra être tenu responsable d'une erreur de planning, d'une perte de données ou de conséquences dans le jeu.</p>

<h2>6. Mises à jour</h2>
<p>Railly peut évoluer, se mettre à jour automatiquement, voir des fonctionnalités ajoutées ou retirées. Une version « bêta » peut être proposée pour tester des nouveautés : elle peut contenir des erreurs.</p>

<h2>7. Propriété intellectuelle</h2>
<p>Le nom Railly, le logo, le code et les contenus de l'application sont la propriété de {escape(c['publisher'])}. Tous droits réservés. Le code source est consultable publiquement, mais sa copie, modification ou republication ne sont pas autorisées sans accord écrit. Le logo que tu importes pour ton alliance reste ta propriété et n'est jamais transmis.</p>

<h2>8. Droit applicable</h2>
<p>Les présentes conditions sont soumises au droit français. Contact : {contact(c)}.</p>
</article>
""")


def mentions(c):
    return page(c, "Mentions légales – Railly", "Mentions légales du site et de l'application Railly.", f"""
<article class="doc">
<h1 style="font-size:46px">Mentions légales</h1>
<p class="meta">Dernière mise à jour : {c['updated']}</p>
<h2>Éditeur</h2>
<p>{escape(c['publisher'])}, éditeur non professionnel. Conformément à l'article 6, III, 2 de la loi n° 2004-575 du 21 juin 2004 pour la confiance dans l'économie numérique, l'identité de l'éditeur a été communiquée à l'hébergeur.<br>Contact : {contact(c)}</p>
<h2>Hébergement</h2>
<p>GitHub, Inc. (GitHub Pages et GitHub Releases), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis – github.com</p>
<h2>Propriété intellectuelle</h2>
<p>Nom, logo, textes et code de Railly : © 2026 {escape(c['publisher'])}, tous droits réservés. Last War: Survival est une marque de son propriétaire ; Railly est un outil non officiel sans lien avec lui.</p>
<h2>Données personnelles</h2>
<p>Voir la <a href="confidentialite.html">politique de confidentialité</a>.</p>
</article>
""")

# Nouveautés : la plus récente en premier. Ajouter une entrée à chaque mise à jour diffusée en stable.
CHANGES = [
    ("14 décembre 2026", [
        "Tour non effectué (par exemple un VIP non mis à temps) : la place reste vide et le membre retrouve son tour après les 7 prochains jours, sans changer le planning déjà annoncé (bouton Remplacer).",
        "Vignette de la semaine : les 7 prochains jours sur une seule image, en un clic depuis le bandeau.",
        "Règles de rotation : réserve le rôle de conducteur ou de VIP à certains rangs (R4 et R5 par exemple), dans Réglages.",
        "Un membre peut être exclu des tours sans quitter la liste, perdre un tour sans être replanifié, ou être signalé « pas venu ».",
        "Import de la liste des membres depuis des captures d'écran du jeu (onglet Membres), à vérifier avant d'importer.",
        "Widget Android : les trains du jour sur l'écran d'accueil (appui long sur l'écran d'accueil › Widgets › Railly). Nécessite le dernier APK.",
        "Railly est maintenant disponible en anglais, espagnol, allemand, italien et portugais, avec une langue à part pour les messages, vignettes et rappels (Réglages › Langue).",
        "Sauvegarde automatique chaque semaine : sur Android, dans Téléchargements › Railly (les 4 dernières sont gardées) ; sur iPhone et ordinateur, un rappel. Nécessite le dernier APK.",
        "Encadré « Quoi de neuf ? » au lancement après une mise à jour.",
        "Nouveau logo Railly : un train jaune entre deux flèches de rotation, pour l'icône de l'appli, le site et les notifications.",
        "Choix du logo de l'alliance dans Réglages → Alliance : cinq logos prêts à l'emploi, un logo avec les lettres de ton alliance, ou ta propre image.",
        "Thème personnalisé pour les affiches : couleurs, titre, sous-titre et motif, ou couleurs reprises de ton logo.",
        "Guide d'utilisation et page Nouveautés, accessibles depuis Réglages → À propos.",
    ]),
    ("11 décembre 2026", [
        "L'appli devient Railly – Alliance Train Manager et s'ouvre à toutes les alliances : nom et logo configurables.",
        "Deux canaux de mise à jour : stable pour tous, bêta pour tester les nouveautés en avant-première.",
        "Nouvelle rubrique À propos : contact et signalement de bug, documents légaux, site.",
        "Mise à jour automatique plus fiable.",
    ]),
    ("9 décembre 2026", [
        "Première version : rotation automatique des 2 trains (1 conducteur et 1 VIP chacun), import de la liste des membres, absences.",
        "Remplacement d'un joueur, par échange de tours ou remplacement simple, sans décaler les autres.",
        "Message du jour à coller dans le chat et vignette illustrée à copier, partager ou enregistrer dans l'album.",
        "Thèmes de saison animés (neige, confettis, notes…) et thème Cyber néon par défaut.",
        "Appli Android avec rappel quotidien et mise à jour automatique.",
    ]),
]


def nouveautes(c):
    rel = "".join(
        f'<section class="box rel"><p class="when">{escape(d)}</p><ul>' + "".join(f"<li>{escape(i)}</li>" for i in items) + "</ul></section>"
        for d, items in CHANGES)
    return page(c, "Nouveautés – Railly", "Historique des mises à jour de Railly – Alliance Train Manager.", here="nouveautes.html", body=f"""
<article class="doc">
<h1 style="font-size:44px">Nouveautés</h1>
<p class="meta">Les évolutions de Railly, de la plus récente à la plus ancienne. L'appli se met à jour toute seule au lancement.</p>
{rel}
</article>
""")


def guide(c):
    return page(c, "Guide d'utilisation – Railly", "Bien démarrer avec Railly : liste des membres, planning, absences, remplacements, messages, vignettes et sauvegarde.", here="guide.html", body="""
<article class="doc">
<h1 style="font-size:44px">Guide d'utilisation</h1>
<p class="meta">Tout ce qu'il faut pour gérer les trains de ton alliance avec Railly.</p>
<ol class="toc">
<li><a href="#demarrer">Démarrer en 5 minutes</a></li>
<li><a href="#quotidien">Au quotidien</a></li>
<li><a href="#absences">Absences</a></li>
<li><a href="#remplacer">Remplacer un joueur, modifier un jour</a></li>
<li><a href="#membres">Arrivées et départs</a></li>
<li><a href="#diffuser">Messages, affiches et calendriers</a></li>
<li><a href="#perso">Personnaliser</a></li>
<li><a href="#sauvegarde">Sauvegarde et passage de relais</a></li>
<li><a href="#maj">Mises à jour et langue</a></li>
<li><a href="#faq">Questions fréquentes</a></li>
</ol>

<h2 id="demarrer">1. Démarrer en 5 minutes</h2>
<ol>
<li><strong>Nom de l'alliance</strong> : au premier lancement, indique le nom ou le tag de ton alliance, puis <kbd>Valider</kbd>. Il apparaît dans le titre, les messages, les vignettes et les rappels.</li>
<li><strong>Liste des membres</strong> : onglet <kbd>Membres</kbd> → <em>Importer une liste</em>. Colle un pseudo par ligne, ou choisis un fichier CSV (pseudo ; rang ; puissance). Touche <kbd>Prévisualiser</kbd>, vérifie, puis importe.</li>
<li><strong>Ordre de passage</strong> : l'ordre de la liste est l'ordre des conducteurs. Change-le avec les flèches <kbd>↑</kbd> <kbd>↓</kbd>, ou utilise <kbd>Mélanger l'ordre</kbd>.</li>
<li><strong>Date de début</strong> : onglet <kbd>Réglages</kbd> → <em>Date de début</em>, puis <kbd>Enregistrer</kbd>. Le planning du cycle complet s'affiche.</li>
<li><strong>Horaires (facultatif)</strong> : indique l'heure des trains 1 et 2 si ton alliance a des heures fixes, et l'heure du rappel quotidien.</li>
</ol>

<h2 id="quotidien">2. Au quotidien</h2>
<ul>
<li>L'onglet <kbd>Planning</kbd> montre les trains du jour : conducteur et VIP de chaque train.</li>
<li><kbd>Copier le message du jour</kbd> : un texte prêt à coller dans le chat d'alliance ou sur Discord.</li>
<li><kbd>Copier la vignette du jour</kbd> : une image carrée du jour. Sur Android, elle est aussi enregistrée dans l'album : dans le jeu, ajoute-la au chat avec le bouton « + ».</li>
<li><kbd>Vignette de la semaine</kbd> : les 7 prochains jours sur une seule image, à envoyer dans le chat du jeu à la place du message texte, souvent trop long.</li>
<li>Sur Android, une notification te rappelle chaque jour les trains, à l'heure choisie dans les réglages.</li>
</ul>

<h2 id="absences">3. Absences</h2>
<p>Onglet <kbd>Absences</kbd> : choisis le membre, les dates <em>du</em> et <em>au</em>, un motif si tu veux, puis <kbd>Ajouter</kbd>. Le membre est sauté pendant son absence, garde sa place et passe dès son retour. Les autres avancent d'un cran.</p>

<h2 id="remplacer">4. Remplacer un joueur, modifier un jour</h2>
<ul>
<li><strong>Remplacer</strong> : sur le jour concerné du planning, touche <kbd>Remplacer</kbd>. En <em>échange de tours</em>, les deux joueurs inversent leurs passages. En <em>remplacement simple</em>, le remplaçant passe ce jour-là sans que la rotation des autres bouge.</li>
<li><strong>Modifier</strong> : <kbd>Modifier</kbd> permet de choisir à la main les 4 personnes d'un jour. <kbd>Rétablir l'automatique</kbd> annule la modification.</li>
<li>Après un changement, un encadré récapitule les jours modifiés : tu peux copier le message des changements ou créer l'affiche correspondante.</li>
</ul>

<h2 id="membres">5. Arrivées et départs</h2>
<ul>
<li><strong>Nouveau membre</strong> : onglet <kbd>Membres</kbd> → <em>Ajouter un membre</em>. Il est ajouté à la fin de la rotation.</li>
<li><strong>Départ</strong> : <kbd>Retirer</kbd> sur sa ligne. Il passe dans <em>Anciens membres</em> avec son historique ; <kbd>Réintégrer</kbd> le remet dans la rotation s'il revient.</li>
<li><strong>Historique d'un joueur</strong> : tape son pseudo dans la recherche de l'onglet Membres pour voir ses passages et ses prochains tours.</li>
<li>Les jours passés sont figés : modifier la liste ne change jamais ce qui a déjà eu lieu.</li>
</ul>

<h2 id="regles">5 bis. Rangs, règles, sanctions, captures et widget</h2>
<ul>
<li><strong>Rangs et règles</strong> : règle le rang de chaque membre (R1 à R5) dans l'onglet <kbd>Membres</kbd>, puis <kbd>Réglages</kbd> → <em>Règles de rotation</em> pour réserver le rôle de conducteur et/ou de VIP à certains rangs (par exemple R4 et R5).</li>
<li><strong>Exclure des tours</strong> : le membre reste dans la liste mais n'est plus planifié. <kbd>Remettre dans les tours</kbd> le replace en fin de rotation.</li>
<li><strong>Tour perdu</strong> : sur un jour, <kbd>Remplacer</kbd> → <em>Retirer du tour, sans le replanifier</em>. Son tour compte comme fait, le suivant prend la place.</li>
<li><strong>Tour non effectué</strong> : si un membre n'a pas pu faire son tour sans que ce soit de sa faute (VIP non mis à temps, par exemple), <kbd>Remplacer</kbd> → <em>Tour non effectué, à redonner plus tard</em>. La place reste vide ce jour-là, et il retrouve un tour au même rôle après les 7 prochains jours : le planning et la vignette déjà annoncés ne changent pas.</li>
<li><strong>Pas venu</strong> : sur un jour passé, <kbd>Remplacer</kbd> → <em>Signaler : n'est pas venu</em>. Le compteur apparaît dans la liste des membres et l'historique.</li>
<li><strong>Import par captures d'écran</strong> : onglet <kbd>Membres</kbd> → choisis des captures de la liste des membres du jeu. Les pseudos (et rangs) sont lus puis ajoutés au champ de texte : vérifie-les toujours, le R5 affiché à part en haut du jeu n'est souvent pas lu.</li>
<li><strong>Widget Android</strong> : appui long sur l'écran d'accueil → <em>Widgets</em> → Railly. Il affiche les trains du jour, se met à jour une fois par jour et quand tu ouvres l'appli : il ne consomme quasiment pas de batterie.</li>
</ul>
<h2 id="diffuser">6. Messages, affiches et calendriers</h2>
<ul>
<li><strong>Messages</strong> : onglet <kbd>Diffusion</kbd> → message d'un jour ou <kbd>Copier les 7 jours suivants</kbd>.</li>
<li><strong>Affiches</strong> : vignette du jour, jour choisi, 7 jours, cycle complet ou derniers changements. Choisis le contenu et le thème, puis télécharge ou copie l'image.</li>
<li><strong>Calendriers (.ics)</strong> : le calendrier de l'alliance (30 jours), ou celui d'un seul membre avec ses tours. Envoie-le-lui en privé : une fois ouvert sur son téléphone, il reçoit un rappel avant chacun de ses tours.</li>
</ul>

<h2 id="perso">7. Personnaliser</h2>
<ul>
<li><strong>Logo de l'alliance</strong> : <kbd>Réglages</kbd> → <em>Alliance</em>. Choisis un logo prêt à l'emploi, celui avec les lettres de ton alliance, ou importe ton image (carrée de préférence). Il apparaît dans le bandeau et sur les affiches.</li>
<li><strong>Thèmes</strong> : l'appli et les affiches changent de couleurs selon la saison (Noël, Halloween, été…). Tu peux choisir un thème fixe et couper les animations dans <em>Thèmes de saison</em>.</li>
<li><strong>Thème personnalisé</strong> pour les affiches : onglet Diffusion → <em>Thème personnalisé</em> (couleurs, titre, motif, couleurs du logo).</li>
</ul>

<h2 id="sauvegarde">8. Sauvegarde et passage de relais</h2>
<ul>
<li>Tes données restent sur ton appareil. <strong>Sur Android</strong>, Railly enregistre une sauvegarde automatique chaque semaine dans <em>Téléchargements › Railly</em> et garde les 4 dernières. <strong>Sur iPhone et ordinateur</strong>, un rappel s'affiche chaque semaine : touche <kbd>Sauvegarder maintenant</kbd>.</li>
<li>Tu peux aussi sauvegarder à tout moment : <kbd>Sauvegarde complète (.json)</kbd> dans l'onglet Diffusion. Pense à copier le fichier ailleurs que sur le téléphone (ordinateur, cloud) de temps en temps.</li>
<li><strong>Changer de téléphone</strong> : installe Railly sur le nouveau, puis <em>Restaurer une sauvegarde</em> avec ton fichier .json.</li>
<li><strong>Passer la main à un autre officier</strong> (vacances, départ) : envoie-lui ta sauvegarde, il la restaure chez lui. Au retour, il te renvoie la sienne.</li>
</ul>

<h2 id="maj">9. Mises à jour et langue</h2>
<p>L'appli se met à jour toute seule au lancement, sans perdre tes données. Les évolutions sont listées dans <a href="nouveautes.html">Nouveautés</a>. Pour essayer les nouveautés avant tout le monde : <kbd>Réglages</kbd> → <em>Notifications</em> → <em>Canal de mise à jour</em> → Bêta.</p>
<p>Railly suit la langue de ton téléphone (français, anglais, espagnol, allemand, italien ou portugais). Dans <kbd>Réglages</kbd> → <em>Langue</em>, tu peux changer la langue de l'appli et choisir une autre langue pour les messages, vignettes et rappels : pratique pour une alliance internationale.</p>

<h2 id="faq">10. Questions fréquentes</h2>
<h3>Combien de temps dure un cycle ?</h3>
<p>La moitié du nombre de membres, en jours : chaque jour, 2 conducteurs et 2 VIP passent. Avec 80 membres, un cycle dure 40 jours.</p>
<h3>Pourquoi le premier VIP n'est-il pas le premier de la liste ?</h3>
<p>Les VIP suivent le même ordre que les conducteurs, décalé d'une demi-liste. Ainsi, personne n'est conducteur et VIP à la même période, et il y a toujours 4 personnes différentes par jour.</p>
<h3>Faut-il mon compte du jeu ?</h3>
<p>Non. Railly ne se connecte pas au jeu et ne demande aucun identifiant.</p>
<h3>Un problème ou une idée ?</h3>
<p>Dans l'appli : <kbd>Réglages</kbd> → <em>À propos</em> → <em>Contact et signalement</em>.</p>
</article>
""")


def main():
    import sys as _s
    _s.path.insert(0, str(Path(__file__).resolve().parent))
    from site_texts import UI as _U
    globals()["UI"] = _U
    c = CONFIG
    for l, _ in LANGS[1:]:
        (ROOT / "docs" / l).mkdir(exist_ok=True)
        for kind in TRANSLATED:
            (ROOT / "docs" / l / kind).write_text(page_lang(c, l, kind), encoding="utf-8")
        print("écrit docs/" + l + "/")
    for name, fn in [("index.html", index), ("confidentialite.html", confidentialite),
                     ("conditions.html", conditions), ("mentions-legales.html", mentions),
                     ("guide.html", guide), ("nouveautes.html", nouveautes)]:
        (ROOT / "docs" / name).write_text(fn(c), encoding="utf-8")
        print("écrit docs/" + name)


if __name__ == "__main__":
    main()
