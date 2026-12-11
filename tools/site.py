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
    "email": "",            # adresse de contact publique, ex. railly.app@gmail.com
    "kofi": "",             # lien de soutien, ex. https://ko-fi.com/railly
    "updated": "11 décembre 2026",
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
ol li{margin:4px 0}
@media(max-width:760px){.hero{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
"""

HEAD = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="logo.png">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="manifest" href="manifest.webmanifest">
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700&family=Barlow:wght@400;600;700&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>
<header class="top"><div class="wrap"><img src="logo.png" alt=""><div><a href="./">Railly</a><br><span>Alliance Train Manager</span></div></div></header>
<main class="wrap">
"""


def contact(c):
    e = c["email"]
    return f'<a href="mailto:{escape(e)}">{escape(e)}</a>' if e else "adresse de contact communiquée prochainement"


def foot(c):
    sup = f' · <a href="{escape(c["kofi"])}">Soutenir Railly</a>' if c["kofi"] else ""
    return f"""</main>
<footer><div class="wrap">
<nav><a href="./">Accueil</a><a href="confidentialite.html">Confidentialité</a><a href="conditions.html">Conditions d'utilisation</a><a href="mentions-legales.html">Mentions légales</a></nav>
<p>© 2026 {escape(c["publisher"])} · Railly est un outil non officiel, sans lien avec Last War: Survival ni son éditeur{sup}.</p>
</div></footer>
</body>
</html>
"""


def page(c, title, desc, body):
    return HEAD.format(title=escape(title), desc=escape(desc), css=CSS) + body + foot(c)


def index(c):
    return page(c, "Railly – Alliance Train Manager", "Organise la rotation des trains de ton alliance Last War : planning, absences, remplacements, messages et vignettes. Gratuit, sans compte.", f"""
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
  <div class="box"><h3>Messages et vignettes</h3><p>Copie le message du jour pour le chat d'alliance, ou enregistre la vignette illustrée dans ton album pour l'envoyer.</p></div>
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


def main():
    c = CONFIG
    for name, fn in [("index.html", index), ("confidentialite.html", confidentialite),
                     ("conditions.html", conditions), ("mentions-legales.html", mentions)]:
        (ROOT / "docs" / name).write_text(fn(c), encoding="utf-8")
        print("écrit docs/" + name)


if __name__ == "__main__":
    main()
