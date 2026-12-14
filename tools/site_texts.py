"""Textes traduits du site (accueil, guide, nouveautés). Le français est dans site.py.
Repères remplacés à la génération : [[APK]] lien de l'APK, [[PRE]] chemin vers la racine du site, [[CONTACT]] lien e-mail.
Les pages légales restent en français (version qui fait foi)."""

UI = {
    "en": dict(home="Home", guide="Guide", news="What's new", privacy="Privacy (FR)", terms="Terms (FR)", legal="Legal notice (FR)",
               foot="Railly is an unofficial tool, not affiliated with Last War: Survival or its publisher.", support="Support Railly",
               t_index="Railly – Alliance Train Manager", d_index="Organize your Last War alliance train rotation: schedule, absences, replacements, messages and cards. Free, no account.",
               t_guide="User guide – Railly", d_guide="Get started with Railly: member list, schedule, absences, replacements, messages, cards and backups.",
               t_news="What's new – Railly", d_news="Railly – Alliance Train Manager update history.",
               news_h="What's new", news_lead="Railly updates, newest first. The app updates itself at launch."),
    "es": dict(home="Inicio", guide="Guía", news="Novedades", privacy="Privacidad (FR)", terms="Condiciones (FR)", legal="Aviso legal (FR)",
               foot="Railly es una herramienta no oficial, sin relación con Last War: Survival ni con su editor.", support="Apoyar Railly",
               t_index="Railly – Alliance Train Manager", d_index="Organiza la rotación de los trenes de tu alianza de Last War: planificación, ausencias, sustituciones, mensajes y tarjetas. Gratis, sin cuenta.",
               t_guide="Guía de uso – Railly", d_guide="Empieza con Railly: lista de miembros, planificación, ausencias, sustituciones, mensajes, tarjetas y copias de seguridad.",
               t_news="Novedades – Railly", d_news="Historial de actualizaciones de Railly – Alliance Train Manager.",
               news_h="Novedades", news_lead="Las novedades de Railly, de la más reciente a la más antigua. La app se actualiza sola al abrirse."),
    "de": dict(home="Start", guide="Anleitung", news="Neuigkeiten", privacy="Datenschutz (FR)", terms="Nutzungsbedingungen (FR)", legal="Impressum (FR)",
               foot="Railly ist ein inoffizielles Tool ohne Verbindung zu Last War: Survival oder dessen Herausgeber.", support="Railly unterstützen",
               t_index="Railly – Alliance Train Manager", d_index="Organisiere die Zugrotation deiner Last-War-Allianz: Plan, Abwesenheiten, Vertretungen, Nachrichten und Bildkarten. Kostenlos, ohne Konto.",
               t_guide="Anleitung – Railly", d_guide="Erste Schritte mit Railly: Mitgliederliste, Plan, Abwesenheiten, Vertretungen, Nachrichten, Bildkarten und Sicherungen.",
               t_news="Neuigkeiten – Railly", d_news="Update-Verlauf von Railly – Alliance Train Manager.",
               news_h="Neuigkeiten", news_lead="Die Neuerungen von Railly, die neuesten zuerst. Die App aktualisiert sich beim Start von selbst."),
    "it": dict(home="Home", guide="Guida", news="Novità", privacy="Privacy (FR)", terms="Condizioni (FR)", legal="Note legali (FR)",
               foot="Railly è uno strumento non ufficiale, senza legami con Last War: Survival né con il suo editore.", support="Sostieni Railly",
               t_index="Railly – Alliance Train Manager", d_index="Organizza la rotazione dei treni della tua alleanza di Last War: programma, assenze, sostituzioni, messaggi e schede. Gratis, senza account.",
               t_guide="Guida all'uso – Railly", d_guide="Inizia con Railly: lista dei membri, programma, assenze, sostituzioni, messaggi, schede e backup.",
               t_news="Novità – Railly", d_news="Cronologia degli aggiornamenti di Railly – Alliance Train Manager.",
               news_h="Novità", news_lead="Le novità di Railly, dalla più recente alla più vecchia. L'app si aggiorna da sola all'avvio."),
    "pt": dict(home="Início", guide="Guia", news="Novidades", privacy="Privacidade (FR)", terms="Termos (FR)", legal="Aviso legal (FR)",
               foot="O Railly é uma ferramenta não oficial, sem vínculo com Last War: Survival nem com sua editora.", support="Apoiar o Railly",
               t_index="Railly – Alliance Train Manager", d_index="Organize o rodízio dos trens da sua aliança no Last War: escala, ausências, substituições, mensagens e cartões. Grátis, sem conta.",
               t_guide="Guia de uso – Railly", d_guide="Comece com o Railly: lista de membros, escala, ausências, substituições, mensagens, cartões e backups.",
               t_news="Novidades – Railly", d_news="Histórico de atualizações do Railly – Alliance Train Manager.",
               news_h="Novidades", news_lead="As novidades do Railly, da mais recente à mais antiga. O app se atualiza sozinho ao abrir."),
}

CHANGES = {
    "en": [
        ("December 14, 2026", [
            "Turn not done (for example a VIP not set in time): the spot stays empty and the member gets their turn back after the next 7 days, without changing the schedule already announced (Replace button).",
            "Week card: the next 7 days on a single image, in one tap from the header.",
            "Rotation rules: restrict the conductor or VIP role to some ranks (R4 and R5 for example), in Settings.",
            "A member can be excluded from turns without leaving the list, lose a turn without being rescheduled, or be reported as a no-show.",
            "Import the member list from in-game screenshots (Members tab), to check before importing.",
            "Android widget: today's trains on the home screen (long press on the home screen › Widgets › Railly). Requires the latest APK.",
            "Railly is now available in English, Spanish, German, Italian and Portuguese, with a separate language for messages, cards and reminders (Settings › Language).",
            "Weekly automatic backup: on Android, in Downloads › Railly (the last 4 are kept); on iPhone and computer, a reminder. Requires the latest APK.",
            "“What's new?” box at launch after an update.",
            "New Railly logo: a yellow train between two rotation arrows, for the app icon, the website and notifications.",
            "Alliance logo choice in Settings › Alliance: five ready-made logos, a logo with your alliance's letters, or your own image.",
            "Custom theme for posters: colors, title, subtitle and pattern, or colors taken from your logo.",
            "User guide and What's new page, available from Settings › About.",
        ]),
        ("December 11, 2026", [
            "The app becomes Railly – Alliance Train Manager and opens up to every alliance: configurable name and logo.",
            "Two update channels: stable for everyone, beta to try new features early.",
            "New About section: contact and bug reports, legal documents, website.",
            "More reliable automatic updates.",
        ]),
        ("December 9, 2026", [
            "First version: automatic rotation of the 2 trains (1 conductor and 1 VIP each), member list import, absences.",
            "Player replacement, by turn swap or simple replacement, without shifting the others.",
            "Daily message to paste into the chat and an illustrated card to copy, share or save to the album.",
            "Animated seasonal themes (snow, confetti, music notes…) and Cyber neon theme by default.",
            "Android app with daily reminder and automatic updates.",
        ]),
    ],
    "es": [
        ("14 de diciembre de 2026", [
            "Turno no realizado (por ejemplo, un VIP no asignado a tiempo): el puesto queda vacío y el miembro recupera su turno después de los 7 próximos días, sin cambiar el planning ya anunciado (botón Sustituir).",
            "Tarjeta de la semana: los próximos 7 días en una sola imagen, con un toque desde la cabecera.",
            "Reglas de rotación: reserva el rol de conductor o de VIP a algunos rangos (R4 y R5 por ejemplo), en Ajustes.",
            "Un miembro puede excluirse de los turnos sin salir de la lista, perder un turno sin reprogramarse, o señalarse como «no se presentó».",
            "Importa la lista de miembros desde capturas de pantalla del juego (pestaña Miembros), para revisar antes de importar.",
            "Widget de Android: los trenes del día en la pantalla de inicio (pulsación larga en la pantalla de inicio › Widgets › Railly). Requiere el último APK.",
            "Railly ya está disponible en inglés, español, alemán, italiano y portugués, con un idioma aparte para los mensajes, tarjetas y avisos (Ajustes › Idioma).",
            "Copia de seguridad automática cada semana: en Android, en Descargas › Railly (se guardan las 4 últimas); en iPhone y ordenador, un recordatorio. Requiere el último APK.",
            "Recuadro «¿Qué hay de nuevo?» al abrir la app tras una actualización.",
            "Nuevo logo de Railly: un tren amarillo entre dos flechas de rotación, para el icono de la app, la web y las notificaciones.",
            "Elección del logo de la alianza en Ajustes › Alianza: cinco logos listos, un logo con las letras de tu alianza o tu propia imagen.",
            "Tema personalizado para los carteles: colores, título, subtítulo y motivo, o colores sacados de tu logo.",
            "Guía de uso y página Novedades, desde Ajustes › Acerca de.",
        ]),
        ("11 de diciembre de 2026", [
            "La app pasa a llamarse Railly – Alliance Train Manager y se abre a todas las alianzas: nombre y logo configurables.",
            "Dos canales de actualización: estable para todos, beta para probar las novedades antes.",
            "Nueva sección Acerca de: contacto e incidencias, documentos legales, web.",
            "Actualización automática más fiable.",
        ]),
        ("9 de diciembre de 2026", [
            "Primera versión: rotación automática de los 2 trenes (1 conductor y 1 VIP cada uno), importación de la lista de miembros, ausencias.",
            "Sustitución de un jugador, por intercambio de turnos o sustitución simple, sin mover a los demás.",
            "Mensaje del día para pegar en el chat y tarjeta ilustrada para copiar, compartir o guardar en el álbum.",
            "Temas de temporada animados (nieve, confeti, notas…) y tema Cyber neón por defecto.",
            "App Android con aviso diario y actualización automática.",
        ]),
    ],
    "de": [
        ("14. Dezember 2026", [
            "Runde nicht gemacht (zum Beispiel ein VIP, der nicht rechtzeitig gesetzt wurde): Der Platz bleibt leer und das Mitglied bekommt seine Runde nach den nächsten 7 Tagen zurück, ohne den bereits angekündigten Plan zu ändern (Schaltfläche Vertreten).",
            "Wochen-Bildkarte: die nächsten 7 Tage auf einem Bild, mit einem Tippen im Kopfbereich.",
            "Rotationsregeln: beschränke die Rolle Zugführer oder VIP auf bestimmte Ränge (zum Beispiel R4 und R5), in den Einstellungen.",
            "Ein Mitglied kann von Einsätzen ausgeschlossen werden, ohne die Liste zu verlassen, einen Einsatz ohne Neuplanung verlieren oder als „nicht erschienen“ gemeldet werden.",
            "Import der Mitgliederliste aus Screenshots des Spiels (Tab Mitglieder), vor dem Import zu prüfen.",
            "Android-Widget: die Züge des Tages auf dem Startbildschirm (Startbildschirm lange drücken › Widgets › Railly). Erfordert die neueste APK.",
            "Railly gibt es jetzt auf Englisch, Spanisch, Deutsch, Italienisch und Portugiesisch, mit einer eigenen Sprache für Nachrichten, Bildkarten und Erinnerungen (Einstellungen › Sprache).",
            "Wöchentliche automatische Sicherung: auf Android in Downloads › Railly (die letzten 4 bleiben erhalten); auf iPhone und Computer eine Erinnerung. Erfordert die neueste APK.",
            "Hinweis „Was ist neu?“ beim Start nach einem Update.",
            "Neues Railly-Logo: ein gelber Zug zwischen zwei Rotationspfeilen, für das App-Symbol, die Website und Benachrichtigungen.",
            "Auswahl des Allianz-Logos in Einstellungen › Allianz: fünf fertige Logos, ein Logo mit den Buchstaben deiner Allianz oder dein eigenes Bild.",
            "Eigenes Theme für Plakate: Farben, Titel, Untertitel und Muster, oder Farben aus deinem Logo.",
            "Anleitung und Seite Neuigkeiten, erreichbar über Einstellungen › Über.",
        ]),
        ("11. Dezember 2026", [
            "Die App heißt jetzt Railly – Alliance Train Manager und steht allen Allianzen offen: Name und Logo einstellbar.",
            "Zwei Update-Kanäle: stabil für alle, Beta zum frühen Testen neuer Funktionen.",
            "Neuer Bereich Über: Kontakt und Fehlermeldung, rechtliche Dokumente, Website.",
            "Zuverlässigere automatische Updates.",
        ]),
        ("9. Dezember 2026", [
            "Erste Version: automatische Rotation der 2 Züge (je 1 Zugführer und 1 VIP), Import der Mitgliederliste, Abwesenheiten.",
            "Vertretung eines Spielers per Einsatztausch oder einfacher Vertretung, ohne die anderen zu verschieben.",
            "Tagesnachricht zum Einfügen in den Chat und illustrierte Bildkarte zum Kopieren, Teilen oder Speichern im Album.",
            "Animierte Saison-Themes (Schnee, Konfetti, Noten…) und Cyber-Neon als Standard.",
            "Android-App mit täglicher Erinnerung und automatischen Updates.",
        ]),
    ],
    "it": [
        ("14 dicembre 2026", [
            "Turno non svolto (per esempio un VIP non assegnato in tempo): il posto resta vuoto e il membro riavrà il suo turno dopo i prossimi 7 giorni, senza cambiare il programma già annunciato (pulsante Sostituisci).",
            "Scheda della settimana: i prossimi 7 giorni in una sola immagine, con un tocco dall'intestazione.",
            "Regole di rotazione: riserva il ruolo di conducente o di VIP ad alcuni ranghi (R4 e R5 per esempio), in Impostazioni.",
            "Un membro può essere escluso dai turni senza lasciare la lista, perdere un turno senza essere riprogrammato, o essere segnalato «non si è presentato».",
            "Importa la lista dei membri da screenshot del gioco (scheda Membri), da controllare prima di importare.",
            "Widget Android: i treni del giorno nella schermata Home (pressione lunga sulla schermata Home › Widget › Railly). Richiede l'ultimo APK.",
            "Railly è ora disponibile in inglese, spagnolo, tedesco, italiano e portoghese, con una lingua a parte per messaggi, schede e promemoria (Impostazioni › Lingua).",
            "Backup automatico ogni settimana: su Android, in Download › Railly (si tengono gli ultimi 4); su iPhone e computer, un promemoria. Richiede l'ultimo APK.",
            "Riquadro «Cosa c'è di nuovo?» all'avvio dopo un aggiornamento.",
            "Nuovo logo di Railly: un treno giallo tra due frecce di rotazione, per l'icona dell'app, il sito e le notifiche.",
            "Scelta del logo dell'alleanza in Impostazioni › Alleanza: cinque loghi pronti, un logo con le lettere della tua alleanza o la tua immagine.",
            "Tema personalizzato per le locandine: colori, titolo, sottotitolo e motivo, oppure colori presi dal tuo logo.",
            "Guida all'uso e pagina Novità, da Impostazioni › Informazioni.",
        ]),
        ("11 dicembre 2026", [
            "L'app diventa Railly – Alliance Train Manager e si apre a tutte le alleanze: nome e logo configurabili.",
            "Due canali di aggiornamento: stabile per tutti, beta per provare le novità in anteprima.",
            "Nuova sezione Informazioni: contatti e segnalazioni, documenti legali, sito.",
            "Aggiornamento automatico più affidabile.",
        ]),
        ("9 dicembre 2026", [
            "Prima versione: rotazione automatica dei 2 treni (1 conducente e 1 VIP ciascuno), importazione della lista dei membri, assenze.",
            "Sostituzione di un giocatore, con scambio di turni o sostituzione semplice, senza spostare gli altri.",
            "Messaggio del giorno da incollare nella chat e scheda illustrata da copiare, condividere o salvare nell'album.",
            "Temi stagionali animati (neve, coriandoli, note…) e tema Cyber neon predefinito.",
            "App Android con promemoria giornaliero e aggiornamento automatico.",
        ]),
    ],
    "pt": [
        ("14 de dezembro de 2026", [
            "Turno não realizado (por exemplo, um VIP não definido a tempo): o lugar fica vazio e o membro recupera seu turno depois dos próximos 7 dias, sem mudar o planejamento já anunciado (botão Substituir).",
            "Cartão da semana: os próximos 7 dias em uma só imagem, com um toque no cabeçalho.",
            "Regras de rodízio: reserve o papel de condutor ou de VIP a alguns cargos (R4 e R5, por exemplo), em Configurações.",
            "Um membro pode ser excluído dos turnos sem sair da lista, perder um turno sem ser reagendado ou ser informado como «não compareceu».",
            "Importação da lista de membros a partir de capturas de tela do jogo (aba Membros), para conferir antes de importar.",
            "Widget Android: os trens do dia na tela de início (toque longo na tela de início › Widgets › Railly). Requer o APK mais recente.",
            "O Railly agora está disponível em inglês, espanhol, alemão, italiano e português, com um idioma separado para mensagens, cartões e lembretes (Configurações › Idioma).",
            "Backup automático toda semana: no Android, em Downloads › Railly (os 4 últimos ficam guardados); no iPhone e no computador, um lembrete. Requer o APK mais recente.",
            "Quadro “O que há de novo?” ao abrir depois de uma atualização.",
            "Novo logo do Railly: um trem amarelo entre duas setas de rodízio, para o ícone do app, o site e as notificações.",
            "Escolha do logo da aliança em Configurações › Aliança: cinco logos prontos, um logo com as letras da sua aliança ou sua própria imagem.",
            "Tema personalizado para os pôsteres: cores, título, subtítulo e padrão, ou cores tiradas do seu logo.",
            "Guia de uso e página Novidades, em Configurações › Sobre.",
        ]),
        ("11 de dezembro de 2026", [
            "O app passa a se chamar Railly – Alliance Train Manager e se abre a todas as alianças: nome e logo configuráveis.",
            "Dois canais de atualização: estável para todos, beta para testar as novidades antes.",
            "Nova seção Sobre: contato e problemas, documentos legais, site.",
            "Atualização automática mais confiável.",
        ]),
        ("9 de dezembro de 2026", [
            "Primeira versão: rodízio automático dos 2 trens (1 condutor e 1 VIP cada), importação da lista de membros, ausências.",
            "Substituição de um jogador, por troca de turnos ou substituição simples, sem mexer nos outros.",
            "Mensagem do dia para colar no chat e cartão ilustrado para copiar, compartilhar ou salvar no álbum.",
            "Temas de temporada animados (neve, confete, notas…) e tema Cyber neon padrão.",
            "App Android com lembrete diário e atualização automática.",
        ]),
    ],
}

INDEX = {
"en": """
<section class="hero">
  <div>
    <h1>Your alliance trains, <b>no spreadsheet</b>.</h1>
    <p class="lead">Railly organizes the 2 trains every day: 1 conductor and 1 VIP each, in rotation until everyone has had a turn. Absences, replacements, a message to paste into the chat, the day's card: everything is ready in one tap.</p>
    <div class="cta"><a class="btn pri" href="[[APK]]">Download for Android</a><a class="btn" href="[[PRE]]app/">Open the web version</a></div>
    <p class="meta" style="color:var(--mut);font-size:15px">Free · No account · Your data stays on your phone · Unofficial tool for Last War: Survival</p>
  </div>
  <div class="shots"><img src="[[PRE]]capture-planning.png" alt="Today's schedule with both trains"><img src="[[PRE]]capture-vignette.png" alt="Card of the day to share"></div>
</section>
<h2 style="font-size:34px;margin-top:48px">What Railly does</h2>
<div class="grid">
  <div class="box"><h3>Automatic rotation</h3><p>Import your member list (CSV or copy-paste), pick the start date: the full cycle is calculated, 4 different people every day.</p></div>
  <div class="box"><h3>Absences and replacements</h3><p>An absent player is skipped, then gets their place back. A player can be replaced, by turn swap or simple replacement, without shifting the others.</p></div>
  <div class="box"><h3>Messages and cards</h3><p>Copy the daily message for the alliance chat, or save the day or week card to your album to send it.</p></div>
  <div class="box"><h3>Reminders</h3><p>A daily notification (Android app) with the day's trains. Optional .ics calendars per member.</p></div>
  <div class="box"><h3>Made for your alliance</h3><p>Your alliance name and logo, seasonal themes (Christmas, Halloween, summer…), history of every member. Available in 6 languages.</p></div>
  <div class="box"><h3>Your data stays yours</h3><p>No account, no game login, no data collection: the list and the schedule stay on your device. Automatic backups to change phones.</p></div>
</div>
<h2 style="font-size:34px;margin-top:48px" id="installer">Install Railly</h2>
<div class="grid">
  <div class="box"><h3>Android (app)</h3><ol>
    <li>Tap <a href="[[APK]]">Download for Android</a>.</li>
    <li>Open the downloaded <em>TrainsNMSL.apk</em> file.</li>
    <li>Allow installing from this source if Android asks.</li>
    <li>Open Railly, enter your alliance name, import your members.</li></ol>
    <p class="meta" style="color:var(--mut);font-size:15px">The app updates itself at launch.</p></div>
  <div class="box"><h3>iPhone and iPad (web version)</h3><ol>
    <li>Open <a href="[[PRE]]app/">the web version</a> in <strong>Safari</strong>.</li>
    <li>Tap <strong>Share</strong>, then <strong>Add to Home Screen</strong>.</li>
    <li>Launch Railly from the icon: it works like an app.</li></ol>
    <p class="meta" style="color:var(--mut);font-size:15px">Important: always launch it from the icon, Safari may erase data of a site not added to the home screen. Back up from time to time. No notifications on iPhone.</p></div>
  <div class="box"><h3>Computer</h3><p>Open <a href="[[PRE]]app/">the web version</a> in your browser. It also works offline once loaded.</p></div>
</div>
<p style="margin-top:20px">Need help getting started? Read the <a href="guide.html">user guide</a>. Latest changes are in <a href="nouveautes.html">What's new</a>.</p>
<h2 style="font-size:34px;margin-top:48px">Contact</h2>
<p>A bug, an idea? Use <strong>Settings → About → Contact and bug reports</strong> in the app, or write to [[CONTACT]].</p>
""",
"es": """
<section class="hero">
  <div>
    <h1>Los trenes de tu alianza, <b>sin hoja de cálculo</b>.</h1>
    <p class="lead">Railly organiza cada día los 2 trenes: 1 conductor y 1 VIP cada uno, en rotación hasta que todos hayan pasado. Ausencias, sustituciones, mensaje para pegar en el chat, tarjeta del día: todo listo en un toque.</p>
    <div class="cta"><a class="btn pri" href="[[APK]]">Descargar para Android</a><a class="btn" href="[[PRE]]app/">Abrir la versión web</a></div>
    <p class="meta" style="color:var(--mut);font-size:15px">Gratis · Sin cuenta · Tus datos se quedan en tu teléfono · Herramienta no oficial para Last War: Survival</p>
  </div>
  <div class="shots"><img src="[[PRE]]capture-planning.png" alt="Planificación del día con los dos trenes"><img src="[[PRE]]capture-vignette.png" alt="Tarjeta del día para compartir"></div>
</section>
<h2 style="font-size:34px;margin-top:48px">Qué hace Railly</h2>
<div class="grid">
  <div class="box"><h3>Rotación automática</h3><p>Importa tu lista de miembros (CSV o copiar y pegar), elige la fecha de inicio: se calcula el ciclo completo, 4 personas distintas cada día.</p></div>
  <div class="box"><h3>Ausencias y sustituciones</h3><p>Un ausente se salta y luego recupera su lugar. Un jugador puede ser sustituido, por intercambio de turnos o sustitución simple, sin mover a los demás.</p></div>
  <div class="box"><h3>Mensajes y tarjetas</h3><p>Copia el mensaje del día para el chat de la alianza, o guarda la tarjeta del día o de la semana en tu álbum para enviarla.</p></div>
  <div class="box"><h3>Avisos</h3><p>Una notificación cada día (app Android) con los trenes del día. Calendarios .ics por miembro como opción.</p></div>
  <div class="box"><h3>A la medida de tu alianza</h3><p>Nombre y logo de tu alianza, temas de temporada (Navidad, Halloween, verano…), historial de cada miembro. Disponible en 6 idiomas.</p></div>
  <div class="box"><h3>Tus datos son tuyos</h3><p>Sin cuenta, sin acceso al juego, sin recogida de datos: la lista y la planificación se quedan en tu dispositivo. Copias automáticas para cambiar de teléfono.</p></div>
</div>
<h2 style="font-size:34px;margin-top:48px" id="installer">Instalar Railly</h2>
<div class="grid">
  <div class="box"><h3>Android (app)</h3><ol>
    <li>Toca <a href="[[APK]]">Descargar para Android</a>.</li>
    <li>Abre el archivo <em>TrainsNMSL.apk</em> descargado.</li>
    <li>Permite instalar desde esta fuente si Android lo pide.</li>
    <li>Abre Railly, escribe el nombre de tu alianza, importa tus miembros.</li></ol>
    <p class="meta" style="color:var(--mut);font-size:15px">La app se actualiza sola al abrirse.</p></div>
  <div class="box"><h3>iPhone y iPad (versión web)</h3><ol>
    <li>Abre <a href="[[PRE]]app/">la versión web</a> en <strong>Safari</strong>.</li>
    <li>Toca <strong>Compartir</strong> y luego <strong>Añadir a pantalla de inicio</strong>.</li>
    <li>Abre Railly desde el icono: funciona como una app.</li></ol>
    <p class="meta" style="color:var(--mut);font-size:15px">Importante: ábrela siempre desde el icono, Safari puede borrar los datos de un sitio no añadido a la pantalla de inicio. Haz una copia de vez en cuando. Sin notificaciones en iPhone.</p></div>
  <div class="box"><h3>Ordenador</h3><p>Abre <a href="[[PRE]]app/">la versión web</a> en tu navegador. También funciona sin conexión una vez cargada.</p></div>
</div>
<p style="margin-top:20px">¿Necesitas ayuda para empezar? Lee la <a href="guide.html">guía de uso</a>. Los últimos cambios están en <a href="nouveautes.html">Novedades</a>.</p>
<h2 style="font-size:34px;margin-top:48px">Contacto</h2>
<p>¿Un error, una idea? Usa <strong>Ajustes → Acerca de → Contacto e incidencias</strong> en la app, o escribe a [[CONTACT]].</p>
""",
"de": """
<section class="hero">
  <div>
    <h1>Die Züge deiner Allianz, <b>ohne Tabelle</b>.</h1>
    <p class="lead">Railly organisiert jeden Tag die 2 Züge: je 1 Zugführer und 1 VIP, in Rotation, bis jeder dran war. Abwesenheiten, Vertretungen, Nachricht für den Chat, Bildkarte des Tages: alles mit einem Tippen bereit.</p>
    <div class="cta"><a class="btn pri" href="[[APK]]">Für Android herunterladen</a><a class="btn" href="[[PRE]]app/">Webversion öffnen</a></div>
    <p class="meta" style="color:var(--mut);font-size:15px">Kostenlos · Ohne Konto · Deine Daten bleiben auf deinem Telefon · Inoffizielles Tool für Last War: Survival</p>
  </div>
  <div class="shots"><img src="[[PRE]]capture-planning.png" alt="Tagesplan mit beiden Zügen"><img src="[[PRE]]capture-vignette.png" alt="Bildkarte des Tages zum Teilen"></div>
</section>
<h2 style="font-size:34px;margin-top:48px">Was Railly kann</h2>
<div class="grid">
  <div class="box"><h3>Automatische Rotation</h3><p>Importiere deine Mitgliederliste (CSV oder Kopieren und Einfügen), wähle das Startdatum: der ganze Zyklus wird berechnet, jeden Tag 4 verschiedene Personen.</p></div>
  <div class="box"><h3>Abwesenheiten und Vertretungen</h3><p>Ein Abwesender wird übersprungen und bekommt danach seinen Platz zurück. Ein Spieler kann vertreten werden, per Einsatztausch oder einfacher Vertretung, ohne die anderen zu verschieben.</p></div>
  <div class="box"><h3>Nachrichten und Bildkarten</h3><p>Kopiere die Tagesnachricht für den Allianz-Chat oder speichere die Bildkarte des Tages oder der Woche im Album, um sie zu verschicken.</p></div>
  <div class="box"><h3>Erinnerungen</h3><p>Jeden Tag eine Benachrichtigung (Android-App) mit den Zügen des Tages. Optional .ics-Kalender pro Mitglied.</p></div>
  <div class="box"><h3>Für deine Allianz</h3><p>Name und Logo deiner Allianz, Saison-Themes (Weihnachten, Halloween, Sommer…), Verlauf jedes Mitglieds. In 6 Sprachen verfügbar.</p></div>
  <div class="box"><h3>Deine Daten gehören dir</h3><p>Kein Konto, keine Spiel-Zugangsdaten, keine Datensammlung: Liste und Plan bleiben auf deinem Gerät. Automatische Sicherungen für den Telefonwechsel.</p></div>
</div>
<h2 style="font-size:34px;margin-top:48px" id="installer">Railly installieren</h2>
<div class="grid">
  <div class="box"><h3>Android (App)</h3><ol>
    <li>Tippe auf <a href="[[APK]]">Für Android herunterladen</a>.</li>
    <li>Öffne die heruntergeladene Datei <em>TrainsNMSL.apk</em>.</li>
    <li>Erlaube die Installation aus dieser Quelle, wenn Android fragt.</li>
    <li>Öffne Railly, gib den Namen deiner Allianz ein, importiere deine Mitglieder.</li></ol>
    <p class="meta" style="color:var(--mut);font-size:15px">Die App aktualisiert sich beim Start von selbst.</p></div>
  <div class="box"><h3>iPhone und iPad (Webversion)</h3><ol>
    <li>Öffne <a href="[[PRE]]app/">die Webversion</a> in <strong>Safari</strong>.</li>
    <li>Tippe auf <strong>Teilen</strong> und dann auf <strong>Zum Home-Bildschirm</strong>.</li>
    <li>Starte Railly über das Symbol: es funktioniert wie eine App.</li></ol>
    <p class="meta" style="color:var(--mut);font-size:15px">Wichtig: starte es immer über das Symbol, Safari kann Daten einer Website löschen, die nicht zum Home-Bildschirm hinzugefügt wurde. Mache ab und zu eine Sicherung. Keine Benachrichtigungen auf dem iPhone.</p></div>
  <div class="box"><h3>Computer</h3><p>Öffne <a href="[[PRE]]app/">die Webversion</a> in deinem Browser. Einmal geladen funktioniert sie auch offline.</p></div>
</div>
<p style="margin-top:20px">Brauchst du Hilfe beim Start? Lies die <a href="guide.html">Anleitung</a>. Die letzten Änderungen findest du unter <a href="nouveautes.html">Neuigkeiten</a>.</p>
<h2 style="font-size:34px;margin-top:48px">Kontakt</h2>
<p>Ein Fehler, eine Idee? Nutze in der App <strong>Einstellungen → Über → Kontakt und Fehlermeldung</strong> oder schreibe an [[CONTACT]].</p>
""",
"it": """
<section class="hero">
  <div>
    <h1>I treni della tua alleanza, <b>senza fogli di calcolo</b>.</h1>
    <p class="lead">Railly organizza ogni giorno i 2 treni: 1 conducente e 1 VIP ciascuno, a rotazione finché tutti sono passati. Assenze, sostituzioni, messaggio da incollare nella chat, scheda del giorno: tutto pronto con un tocco.</p>
    <div class="cta"><a class="btn pri" href="[[APK]]">Scarica per Android</a><a class="btn" href="[[PRE]]app/">Apri la versione web</a></div>
    <p class="meta" style="color:var(--mut);font-size:15px">Gratis · Senza account · I tuoi dati restano sul telefono · Strumento non ufficiale per Last War: Survival</p>
  </div>
  <div class="shots"><img src="[[PRE]]capture-planning.png" alt="Programma del giorno con i due treni"><img src="[[PRE]]capture-vignette.png" alt="Scheda del giorno da condividere"></div>
</section>
<h2 style="font-size:34px;margin-top:48px">Cosa fa Railly</h2>
<div class="grid">
  <div class="box"><h3>Rotazione automatica</h3><p>Importa la lista dei membri (CSV o copia e incolla), scegli la data di inizio: viene calcolato il ciclo completo, 4 persone diverse ogni giorno.</p></div>
  <div class="box"><h3>Assenze e sostituzioni</h3><p>Un assente viene saltato e poi riprende il suo posto. Un giocatore può essere sostituito, con scambio di turni o sostituzione semplice, senza spostare gli altri.</p></div>
  <div class="box"><h3>Messaggi e schede</h3><p>Copia il messaggio del giorno per la chat dell'alleanza, o salva la scheda del giorno o della settimana nell'album per inviarla.</p></div>
  <div class="box"><h3>Promemoria</h3><p>Una notifica ogni giorno (app Android) con i treni del giorno. Calendari .ics per membro come opzione.</p></div>
  <div class="box"><h3>Su misura per la tua alleanza</h3><p>Nome e logo della tua alleanza, temi stagionali (Natale, Halloween, estate…), storico di ogni membro. Disponibile in 6 lingue.</p></div>
  <div class="box"><h3>I tuoi dati restano tuoi</h3><p>Nessun account, nessun accesso al gioco, nessuna raccolta di dati: lista e programma restano sul tuo dispositivo. Backup automatici per cambiare telefono.</p></div>
</div>
<h2 style="font-size:34px;margin-top:48px" id="installer">Installare Railly</h2>
<div class="grid">
  <div class="box"><h3>Android (app)</h3><ol>
    <li>Tocca <a href="[[APK]]">Scarica per Android</a>.</li>
    <li>Apri il file <em>TrainsNMSL.apk</em> scaricato.</li>
    <li>Consenti l'installazione da questa origine se Android lo chiede.</li>
    <li>Apri Railly, inserisci il nome della tua alleanza, importa i membri.</li></ol>
    <p class="meta" style="color:var(--mut);font-size:15px">L'app si aggiorna da sola all'avvio.</p></div>
  <div class="box"><h3>iPhone e iPad (versione web)</h3><ol>
    <li>Apri <a href="[[PRE]]app/">la versione web</a> in <strong>Safari</strong>.</li>
    <li>Tocca <strong>Condividi</strong> e poi <strong>Aggiungi alla schermata Home</strong>.</li>
    <li>Avvia Railly dall'icona: funziona come un'app.</li></ol>
    <p class="meta" style="color:var(--mut);font-size:15px">Importante: avviala sempre dall'icona, Safari può cancellare i dati di un sito non aggiunto alla schermata Home. Fai un backup ogni tanto. Niente notifiche su iPhone.</p></div>
  <div class="box"><h3>Computer</h3><p>Apri <a href="[[PRE]]app/">la versione web</a> nel browser. Funziona anche offline una volta caricata.</p></div>
</div>
<p style="margin-top:20px">Serve aiuto per iniziare? Leggi la <a href="guide.html">guida all'uso</a>. Le ultime modifiche sono in <a href="nouveautes.html">Novità</a>.</p>
<h2 style="font-size:34px;margin-top:48px">Contatti</h2>
<p>Un bug, un'idea? Usa <strong>Impostazioni → Informazioni → Contatti e segnalazioni</strong> nell'app, o scrivi a [[CONTACT]].</p>
""",
"pt": """
<section class="hero">
  <div>
    <h1>Os trens da sua aliança, <b>sem planilha</b>.</h1>
    <p class="lead">O Railly organiza os 2 trens todo dia: 1 condutor e 1 VIP cada, em rodízio até todos passarem. Ausências, substituições, mensagem para colar no chat, cartão do dia: tudo pronto com um toque.</p>
    <div class="cta"><a class="btn pri" href="[[APK]]">Baixar para Android</a><a class="btn" href="[[PRE]]app/">Abrir a versão web</a></div>
    <p class="meta" style="color:var(--mut);font-size:15px">Grátis · Sem conta · Seus dados ficam no seu celular · Ferramenta não oficial para Last War: Survival</p>
  </div>
  <div class="shots"><img src="[[PRE]]capture-planning.png" alt="Escala do dia com os dois trens"><img src="[[PRE]]capture-vignette.png" alt="Cartão do dia para compartilhar"></div>
</section>
<h2 style="font-size:34px;margin-top:48px">O que o Railly faz</h2>
<div class="grid">
  <div class="box"><h3>Rodízio automático</h3><p>Importe a lista de membros (CSV ou copiar e colar), escolha a data de início: o ciclo completo é calculado, 4 pessoas diferentes todo dia.</p></div>
  <div class="box"><h3>Ausências e substituições</h3><p>Um ausente é pulado e depois recupera o lugar. Um jogador pode ser substituído, por troca de turnos ou substituição simples, sem mexer nos outros.</p></div>
  <div class="box"><h3>Mensagens e cartões</h3><p>Copie a mensagem do dia para o chat da aliança, ou salve o cartão do dia ou da semana no álbum para enviar.</p></div>
  <div class="box"><h3>Lembretes</h3><p>Uma notificação por dia (app Android) com os trens do dia. Calendários .ics por membro como opção.</p></div>
  <div class="box"><h3>Feito para sua aliança</h3><p>Nome e logo da sua aliança, temas de temporada (Natal, Halloween, verão…), histórico de cada membro. Disponível em 6 idiomas.</p></div>
  <div class="box"><h3>Seus dados são seus</h3><p>Sem conta, sem login do jogo, sem coleta de dados: a lista e a escala ficam no seu aparelho. Backups automáticos para trocar de celular.</p></div>
</div>
<h2 style="font-size:34px;margin-top:48px" id="installer">Instalar o Railly</h2>
<div class="grid">
  <div class="box"><h3>Android (app)</h3><ol>
    <li>Toque em <a href="[[APK]]">Baixar para Android</a>.</li>
    <li>Abra o arquivo <em>TrainsNMSL.apk</em> baixado.</li>
    <li>Permita a instalação desta fonte se o Android pedir.</li>
    <li>Abra o Railly, informe o nome da sua aliança, importe os membros.</li></ol>
    <p class="meta" style="color:var(--mut);font-size:15px">O app se atualiza sozinho ao abrir.</p></div>
  <div class="box"><h3>iPhone e iPad (versão web)</h3><ol>
    <li>Abra <a href="[[PRE]]app/">a versão web</a> no <strong>Safari</strong>.</li>
    <li>Toque em <strong>Compartilhar</strong> e depois em <strong>Adicionar à Tela de Início</strong>.</li>
    <li>Abra o Railly pelo ícone: ele funciona como um app.</li></ol>
    <p class="meta" style="color:var(--mut);font-size:15px">Importante: abra sempre pelo ícone, o Safari pode apagar os dados de um site não adicionado à tela de início. Faça um backup de vez em quando. Sem notificações no iPhone.</p></div>
  <div class="box"><h3>Computador</h3><p>Abra <a href="[[PRE]]app/">a versão web</a> no navegador. Ela também funciona offline depois de carregada.</p></div>
</div>
<p style="margin-top:20px">Precisa de ajuda para começar? Leia o <a href="guide.html">guia de uso</a>. As últimas mudanças estão em <a href="nouveautes.html">Novidades</a>.</p>
<h2 style="font-size:34px;margin-top:48px">Contato</h2>
<p>Um bug, uma ideia? Use <strong>Configurações → Sobre → Contato e problemas</strong> no app, ou escreva para [[CONTACT]].</p>
""",
}
