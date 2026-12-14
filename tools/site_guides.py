"""Guide d'utilisation traduit (le français est dans site.py). Les noms de boutons reprennent les traductions de l'appli (i18n/*.json)."""

GUIDE = {
"en": """
<h1 style="font-size:44px">User guide</h1>
<p class="meta">Everything you need to run your alliance trains with Railly.</p>
<ol class="toc">
<li><a href="#start">Get started in 5 minutes</a></li><li><a href="#daily">Every day</a></li><li><a href="#absences">Absences</a></li>
<li><a href="#replace">Replace a player, edit a day</a></li><li><a href="#members">Arrivals and departures</a></li><li><a href="#share">Messages, posters and calendars</a></li>
<li><a href="#custom">Customize</a></li><li><a href="#backup">Backup and handover</a></li><li><a href="#updates">Updates and language</a></li><li><a href="#faq">FAQ</a></li>
</ol>
<h2 id="start">1. Get started in 5 minutes</h2>
<ol>
<li><strong>Alliance name</strong>: at first launch, enter your alliance name or tag, then <kbd>Confirm</kbd>. It appears in the title, messages, cards and reminders.</li>
<li><strong>Member list</strong>: <kbd>Members</kbd> tab → <em>Import a list</em>. Paste one player name per line, or choose a CSV file (name ; rank ; power). Tap <kbd>Preview</kbd>, check, then import.</li>
<li><strong>Turn order</strong>: the list order is the conductor order. Change it with the <kbd>↑</kbd> <kbd>↓</kbd> arrows, or use <kbd>Shuffle order</kbd>.</li>
<li><strong>Start date</strong>: <kbd>Settings</kbd> tab → <em>Start date</em>, then <kbd>Save</kbd>. The schedule for the full cycle appears.</li>
<li><strong>Times (optional)</strong>: enter the times of trains 1 and 2 if your alliance has fixed times, and the daily reminder time.</li>
</ol>
<h2 id="daily">2. Every day</h2>
<ul>
<li>The <kbd>Schedule</kbd> tab shows today's trains: conductor and VIP of each train.</li>
<li><kbd>Copy today's message</kbd>: a text ready to paste into the alliance chat or Discord.</li>
<li><kbd>Copy today's card</kbd>: a square image of the day. On Android it is also saved to the album: in the game, add it to the chat with the “+” button.</li>
<li><kbd>Week card</kbd>: the next 7 days on a single image, to send in the game chat instead of the text message, which is often too long.</li>
<li>On Android, a notification reminds you of the trains every day, at the time set in Settings.</li>
</ul>
<h2 id="absences">3. Absences</h2>
<p><kbd>Absences</kbd> tab: pick the member, the <em>From</em> and <em>To</em> dates, a reason if you want, then <kbd>Add</kbd>. The member is skipped during their absence, keeps their place and gets their turn as soon as they return. The others move up one step.</p>
<h2 id="replace">4. Replace a player, edit a day</h2>
<ul>
<li><strong>Replace</strong>: on that day in the schedule, tap <kbd>Replace</kbd>. With <em>Turn swap</em>, the two players exchange their turns. With <em>Simple replacement</em>, the replacement plays that day and nobody else's rotation moves.</li>
<li><strong>Edit</strong>: <kbd>Edit</kbd> lets you pick the 4 people of a day by hand. <kbd>Back to automatic</kbd> cancels the change.</li>
<li>After a change, a box lists the days that changed: you can copy the change message or create the matching poster.</li>
</ul>
<h2 id="members">5. Arrivals and departures</h2>
<ul>
<li><strong>New member</strong>: <kbd>Members</kbd> tab → <em>Add a member</em>. They are added at the end of the rotation.</li>
<li><strong>Departure</strong>: <kbd>Remove</kbd> on their line. They move to <em>Former members</em> with their history; <kbd>Bring back</kbd> puts them back in the rotation if they return.</li>
<li><strong>Player history</strong>: type their name in the search of the Members tab to see their turns and next turns.</li>
<li>Past days are locked: changing the list never changes what has already happened.</li>
</ul>
<h2 id="rules">5b. Ranks, rules, penalties, screenshots and widget</h2>
<ul>
<li><strong>Ranks and rules</strong>: set each member's rank (R1 to R5) in the <kbd>Members</kbd> tab, then <kbd>Settings</kbd> → <em>Rotation rules</em> to restrict the conductor and/or VIP role to some ranks (for example R4 and R5).</li>
<li><strong>Exclude from turns</strong>: the member stays in the list but is no longer scheduled. <kbd>Put back in turns</kbd> adds them back at the end of the rotation.</li>
<li><strong>Lost turn</strong>: on a day, <kbd>Replace</kbd> → <em>Remove from the turn, without rescheduling</em>. Their turn counts as done, the next one takes the place.</li>
<li><strong>Turn not done</strong>: if a member couldn't do their turn through no fault of their own (a VIP not set in time, for example), <kbd>Replace</kbd> → <em>Turn not done, give it back later</em>. The spot stays empty that day, and they get a turn back in the same role after the next 7 days: the schedule and card already announced don't change.</li>
<li><strong>No-show</strong>: on a past day, <kbd>Replace</kbd> → <em>Report: didn't show up</em>. The counter shows in the member list and history.</li>
<li><strong>Import from screenshots</strong>: <kbd>Members</kbd> tab → pick screenshots of the in-game member list. Names (and ranks) are read and added to the text box: always check them, the R5 shown separately at the top in the game is often not read.</li>
<li><strong>Android widget</strong>: long press on the home screen → <em>Widgets</em> → Railly. It shows today's trains, updates once a day and when you open the app: it uses almost no battery.</li>
</ul>
<h2 id="share">6. Messages, posters and calendars</h2>
<ul>
<li><strong>Messages</strong>: <kbd>Share</kbd> tab → message of a day or <kbd>Copy the next 7 days</kbd>.</li>
<li><strong>Posters</strong>: today's card, chosen day, 7 days, full cycle or latest changes. Pick the content and the theme, then download or copy the image.</li>
<li><strong>Calendars (.ics)</strong>: the alliance calendar (30 days), or one member's calendar with their turns. Send it privately: once opened on their phone, they get a reminder before each of their turns.</li>
</ul>
<h2 id="custom">7. Customize</h2>
<ul>
<li><strong>Alliance logo</strong>: <kbd>Settings</kbd> → <em>Alliance</em>. Pick a ready-made logo, the one with your alliance's letters, or import your image (square preferred). It appears in the header and on posters.</li>
<li><strong>Themes</strong>: the app and posters change colors with the season (Christmas, Halloween, summer…). You can choose a fixed theme and turn animations off in <em>Seasonal themes</em>.</li>
<li><strong>Custom theme</strong> for posters: Share tab → <em>Custom theme</em> (colors, title, pattern, logo colors).</li>
</ul>
<h2 id="backup">8. Backup and handover</h2>
<ul>
<li>Your data stays on your device. <strong>On Android</strong>, Railly saves an automatic backup every week in <em>Downloads › Railly</em> and keeps the last 4. <strong>On iPhone and computer</strong>, a reminder shows every week: tap <kbd>Back up now</kbd>.</li>
<li>You can back up at any time: <kbd>Full backup (.json)</kbd> in the Share tab. Copy the file somewhere other than the phone (computer, cloud) from time to time.</li>
<li><strong>Change phones</strong>: install Railly on the new one, then <em>Restore a backup</em> with your .json file.</li>
<li><strong>Hand over to another officer</strong> (holidays, leaving): send them your backup, they restore it. When you're back, they send you theirs.</li>
</ul>
<h2 id="updates">9. Updates and language</h2>
<p>The app updates itself at launch, without losing your data. Changes are listed in <a href="nouveautes.html">What's new</a>. To try new features before everyone else: <kbd>Settings</kbd> → <em>Notifications</em> → <em>Update channel</em> → Beta.</p>
<p>Railly follows your phone's language (English, Spanish, German, Italian, Portuguese or French). In <kbd>Settings</kbd> → <em>Language</em> you can change the app language, and choose a different language for messages, cards and reminders, handy for an international alliance.</p>
<h2 id="faq">10. FAQ</h2>
<h3>How long is a cycle?</h3>
<p>Half the number of members, in days: every day 2 conductors and 2 VIPs play. With 80 members, a cycle lasts 40 days.</p>
<h3>Why isn't the first VIP the first in the list?</h3>
<p>VIPs follow the same order as conductors, shifted by half the list. That way nobody is conductor and VIP in the same period, and there are always 4 different people per day.</p>
<h3>Do I need my game account?</h3>
<p>No. Railly doesn't connect to the game and never asks for a login.</p>
<h3>A problem or an idea?</h3>
<p>In the app: <kbd>Settings</kbd> → <em>About</em> → <em>Contact and bug reports</em>.</p>
""",
"es": """
<h1 style="font-size:44px">Guía de uso</h1>
<p class="meta">Todo lo necesario para gestionar los trenes de tu alianza con Railly.</p>
<ol class="toc">
<li><a href="#start">Empezar en 5 minutos</a></li><li><a href="#daily">Cada día</a></li><li><a href="#absences">Ausencias</a></li>
<li><a href="#replace">Sustituir a un jugador, editar un día</a></li><li><a href="#members">Llegadas y salidas</a></li><li><a href="#share">Mensajes, carteles y calendarios</a></li>
<li><a href="#custom">Personalizar</a></li><li><a href="#backup">Copia de seguridad y relevo</a></li><li><a href="#updates">Actualizaciones e idioma</a></li><li><a href="#faq">Preguntas frecuentes</a></li>
</ol>
<h2 id="start">1. Empezar en 5 minutos</h2>
<ol>
<li><strong>Nombre de la alianza</strong>: al abrir la app por primera vez, escribe el nombre o la etiqueta de tu alianza y toca <kbd>Confirmar</kbd>. Aparece en el título, los mensajes, las tarjetas y los avisos.</li>
<li><strong>Lista de miembros</strong>: pestaña <kbd>Miembros</kbd> → <em>Importar una lista</em>. Pega un nombre por línea, o elige un archivo CSV (nombre ; rango ; poder). Toca <kbd>Vista previa</kbd>, revisa e importa.</li>
<li><strong>Orden de turno</strong>: el orden de la lista es el orden de los conductores. Cámbialo con las flechas <kbd>↑</kbd> <kbd>↓</kbd>, o usa <kbd>Mezclar el orden</kbd>.</li>
<li><strong>Fecha de inicio</strong>: pestaña <kbd>Ajustes</kbd> → <em>Fecha de inicio</em>, luego <kbd>Guardar</kbd>. Aparece la planificación del ciclo completo.</li>
<li><strong>Horarios (opcional)</strong>: indica la hora de los trenes 1 y 2 si tu alianza tiene horas fijas, y la hora del aviso diario.</li>
</ol>
<h2 id="daily">2. Cada día</h2>
<ul>
<li>La pestaña <kbd>Planificación</kbd> muestra los trenes del día: conductor y VIP de cada tren.</li>
<li><kbd>Copiar el mensaje de hoy</kbd>: un texto listo para pegar en el chat de la alianza o en Discord.</li>
<li><kbd>Copiar la tarjeta de hoy</kbd>: una imagen cuadrada del día. En Android también se guarda en el álbum: en el juego, añádela al chat con el botón «+».</li>
<li><kbd>Tarjeta de la semana</kbd>: los próximos 7 días en una sola imagen, para enviar en el chat del juego en lugar del mensaje de texto, a menudo demasiado largo.</li>
<li>En Android, una notificación te recuerda los trenes cada día, a la hora elegida en Ajustes.</li>
</ul>
<h2 id="absences">3. Ausencias</h2>
<p>Pestaña <kbd>Ausencias</kbd>: elige el miembro, las fechas <em>Desde</em> y <em>Hasta</em>, un motivo si quieres, y toca <kbd>Añadir</kbd>. El miembro se salta durante su ausencia, conserva su lugar y pasa en cuanto vuelve. Los demás avanzan un puesto.</p>
<h2 id="replace">4. Sustituir a un jugador, editar un día</h2>
<ul>
<li><strong>Sustituir</strong>: en el día de la planificación, toca <kbd>Sustituir</kbd>. Con <em>Intercambio de turnos</em>, los dos jugadores intercambian sus turnos. Con <em>Sustitución simple</em>, el sustituto juega ese día y la rotación de los demás no cambia.</li>
<li><strong>Editar</strong>: <kbd>Editar</kbd> permite elegir a mano las 4 personas de un día. <kbd>Volver a automático</kbd> anula el cambio.</li>
<li>Tras un cambio, un recuadro resume los días modificados: puedes copiar el mensaje de cambios o crear el cartel correspondiente.</li>
</ul>
<h2 id="members">5. Llegadas y salidas</h2>
<ul>
<li><strong>Nuevo miembro</strong>: pestaña <kbd>Miembros</kbd> → <em>Añadir un miembro</em>. Se añade al final de la rotación.</li>
<li><strong>Salida</strong>: <kbd>Retirar</kbd> en su línea. Pasa a <em>Antiguos miembros</em> con su historial; <kbd>Reincorporar</kbd> lo vuelve a poner en la rotación si regresa.</li>
<li><strong>Historial de un jugador</strong>: escribe su nombre en la búsqueda de la pestaña Miembros para ver sus turnos y los próximos.</li>
<li>Los días pasados están bloqueados: cambiar la lista nunca cambia lo que ya ocurrió.</li>
</ul>
<h2 id="rules">5 bis. Rangos, reglas, sanciones, capturas y widget</h2>
<ul>
<li><strong>Rangos y reglas</strong>: ajusta el rango de cada miembro (R1 a R5) en la pestaña <kbd>Miembros</kbd>, y luego <kbd>Ajustes</kbd> → <em>Reglas de rotación</em> para reservar el rol de conductor y/o VIP a algunos rangos (por ejemplo R4 y R5).</li>
<li><strong>Excluir de los turnos</strong>: el miembro sigue en la lista pero ya no se planifica. <kbd>Volver a los turnos</kbd> lo pone de nuevo al final de la rotación.</li>
<li><strong>Turno perdido</strong>: en un día, <kbd>Sustituir</kbd> → <em>Quitar del turno, sin reprogramarlo</em>. Su turno cuenta como hecho y el siguiente ocupa el lugar.</li>
<li><strong>Turno no realizado</strong>: si un miembro no pudo hacer su turno sin tener la culpa (un VIP no asignado a tiempo, por ejemplo), <kbd>Sustituir</kbd> → <em>Turno no realizado, devolverlo más tarde</em>. El puesto queda vacío ese día y recupera un turno en el mismo rol después de los 7 próximos días: el planning y la tarjeta ya anunciados no cambian.</li>
<li><strong>No se presentó</strong>: en un día pasado, <kbd>Sustituir</kbd> → <em>Señalar: no se presentó</em>. El contador aparece en la lista de miembros y en el historial.</li>
<li><strong>Importar desde capturas</strong>: pestaña <kbd>Miembros</kbd> → elige capturas de la lista de miembros del juego. Los nombres (y rangos) se leen y se añaden al cuadro de texto: revísalos siempre, el R5 que aparece aparte arriba en el juego a menudo no se lee.</li>
<li><strong>Widget de Android</strong>: pulsación larga en la pantalla de inicio → <em>Widgets</em> → Railly. Muestra los trenes del día, se actualiza una vez al día y al abrir la app: casi no gasta batería.</li>
</ul>
<h2 id="share">6. Mensajes, carteles y calendarios</h2>
<ul>
<li><strong>Mensajes</strong>: pestaña <kbd>Compartir</kbd> → mensaje de un día o <kbd>Copiar los próximos 7 días</kbd>.</li>
<li><strong>Carteles</strong>: tarjeta del día, día elegido, 7 días, ciclo completo o últimos cambios. Elige el contenido y el tema, y descarga o copia la imagen.</li>
<li><strong>Calendarios (.ics)</strong>: el calendario de la alianza (30 días), o el de un solo miembro con sus turnos. Envíaselo en privado: al abrirlo en su teléfono, recibe un aviso antes de cada turno.</li>
</ul>
<h2 id="custom">7. Personalizar</h2>
<ul>
<li><strong>Logo de la alianza</strong>: <kbd>Ajustes</kbd> → <em>Alianza</em>. Elige un logo listo, el de las letras de tu alianza, o importa tu imagen (mejor cuadrada). Aparece en la cabecera y en los carteles.</li>
<li><strong>Temas</strong>: la app y los carteles cambian de colores según la temporada (Navidad, Halloween, verano…). Puedes elegir un tema fijo y quitar las animaciones en <em>Temas de temporada</em>.</li>
<li><strong>Tema personalizado</strong> para los carteles: pestaña Compartir → <em>Tema personalizado</em> (colores, título, motivo, colores del logo).</li>
</ul>
<h2 id="backup">8. Copia de seguridad y relevo</h2>
<ul>
<li>Tus datos se quedan en tu dispositivo. <strong>En Android</strong>, Railly guarda una copia automática cada semana en <em>Descargas › Railly</em> y conserva las 4 últimas. <strong>En iPhone y ordenador</strong>, aparece un recordatorio cada semana: toca <kbd>Hacer copia ahora</kbd>.</li>
<li>Puedes hacer una copia en cualquier momento: <kbd>Copia completa (.json)</kbd> en la pestaña Compartir. Copia el archivo fuera del teléfono (ordenador, nube) de vez en cuando.</li>
<li><strong>Cambiar de teléfono</strong>: instala Railly en el nuevo y usa <em>Restaurar una copia</em> con tu archivo .json.</li>
<li><strong>Pasar el relevo a otro oficial</strong> (vacaciones, salida): envíale tu copia y la restaura. A tu vuelta, te envía la suya.</li>
</ul>
<h2 id="updates">9. Actualizaciones e idioma</h2>
<p>La app se actualiza sola al abrirse, sin perder tus datos. Los cambios están en <a href="nouveautes.html">Novedades</a>. Para probar las novedades antes que nadie: <kbd>Ajustes</kbd> → <em>Notificaciones</em> → <em>Canal de actualización</em> → Beta.</p>
<p>Railly sigue el idioma de tu teléfono (español, inglés, alemán, italiano, portugués o francés). En <kbd>Ajustes</kbd> → <em>Idioma</em> puedes cambiar el idioma de la app y elegir otro para los mensajes, tarjetas y avisos, útil para una alianza internacional.</p>
<h2 id="faq">10. Preguntas frecuentes</h2>
<h3>¿Cuánto dura un ciclo?</h3>
<p>La mitad del número de miembros, en días: cada día pasan 2 conductores y 2 VIP. Con 80 miembros, un ciclo dura 40 días.</p>
<h3>¿Por qué el primer VIP no es el primero de la lista?</h3>
<p>Los VIP siguen el mismo orden que los conductores, desplazado media lista. Así nadie es conductor y VIP en el mismo periodo, y siempre hay 4 personas distintas por día.</p>
<h3>¿Hace falta mi cuenta del juego?</h3>
<p>No. Railly no se conecta al juego y nunca pide un acceso.</p>
<h3>¿Un problema o una idea?</h3>
<p>En la app: <kbd>Ajustes</kbd> → <em>Acerca de</em> → <em>Contacto e incidencias</em>.</p>
""",
"de": """
<h1 style="font-size:44px">Anleitung</h1>
<p class="meta">Alles, was du brauchst, um die Züge deiner Allianz mit Railly zu verwalten.</p>
<ol class="toc">
<li><a href="#start">In 5 Minuten starten</a></li><li><a href="#daily">Im Alltag</a></li><li><a href="#absences">Abwesenheiten</a></li>
<li><a href="#replace">Spieler vertreten, Tag ändern</a></li><li><a href="#members">Neuzugänge und Austritte</a></li><li><a href="#share">Nachrichten, Plakate und Kalender</a></li>
<li><a href="#custom">Anpassen</a></li><li><a href="#backup">Sicherung und Übergabe</a></li><li><a href="#updates">Updates und Sprache</a></li><li><a href="#faq">Häufige Fragen</a></li>
</ol>
<h2 id="start">1. In 5 Minuten starten</h2>
<ol>
<li><strong>Name der Allianz</strong>: gib beim ersten Start den Namen oder das Kürzel deiner Allianz ein und tippe auf <kbd>Bestätigen</kbd>. Er erscheint im Titel, in Nachrichten, Bildkarten und Erinnerungen.</li>
<li><strong>Mitgliederliste</strong>: Tab <kbd>Mitglieder</kbd> → <em>Liste importieren</em>. Füge einen Spielernamen pro Zeile ein oder wähle eine CSV-Datei (Name ; Rang ; Macht). Tippe auf <kbd>Vorschau</kbd>, prüfe und importiere.</li>
<li><strong>Reihenfolge</strong>: die Reihenfolge der Liste ist die Reihenfolge der Zugführer. Ändere sie mit den Pfeilen <kbd>↑</kbd> <kbd>↓</kbd> oder nutze <kbd>Reihenfolge mischen</kbd>.</li>
<li><strong>Startdatum</strong>: Tab <kbd>Einstellungen</kbd> → <em>Startdatum</em>, dann <kbd>Speichern</kbd>. Der Plan des ganzen Zyklus erscheint.</li>
<li><strong>Uhrzeiten (optional)</strong>: trage die Uhrzeiten von Zug 1 und 2 ein, wenn deine Allianz feste Zeiten hat, sowie die Uhrzeit der täglichen Erinnerung.</li>
</ol>
<h2 id="daily">2. Im Alltag</h2>
<ul>
<li>Der Tab <kbd>Plan</kbd> zeigt die Züge des Tages: Zugführer und VIP jedes Zuges.</li>
<li><kbd>Heutige Nachricht kopieren</kbd>: ein Text zum Einfügen in den Allianz-Chat oder auf Discord.</li>
<li><kbd>Heutige Bildkarte kopieren</kbd>: ein quadratisches Bild des Tages. Auf Android wird es auch im Album gespeichert: im Spiel fügst du es über die Taste „+“ in den Chat ein.</li>
<li><kbd>Wochen-Bildkarte</kbd>: die nächsten 7 Tage auf einem Bild, für den Spiel-Chat statt der oft zu langen Textnachricht.</li>
<li>Auf Android erinnert dich jeden Tag eine Benachrichtigung an die Züge, zur in den Einstellungen gewählten Uhrzeit.</li>
</ul>
<h2 id="absences">3. Abwesenheiten</h2>
<p>Tab <kbd>Abwesenheiten</kbd>: wähle das Mitglied, die Daten <em>Von</em> und <em>Bis</em>, bei Bedarf einen Grund, dann <kbd>Hinzufügen</kbd>. Das Mitglied wird während der Abwesenheit übersprungen, behält seinen Platz und ist dran, sobald es zurück ist. Die anderen rücken eine Stelle vor.</p>
<h2 id="replace">4. Spieler vertreten, Tag ändern</h2>
<ul>
<li><strong>Vertreten</strong>: tippe am betreffenden Tag im Plan auf <kbd>Vertreten</kbd>. Beim <em>Einsatztausch</em> tauschen die beiden Spieler ihre Einsätze. Bei der <em>Einfachen Vertretung</em> spielt die Vertretung an diesem Tag, und die Rotation der anderen bleibt gleich.</li>
<li><strong>Ändern</strong>: mit <kbd>Ändern</kbd> wählst du die 4 Personen eines Tages von Hand. <kbd>Zurück auf automatisch</kbd> macht die Änderung rückgängig.</li>
<li>Nach einer Änderung listet ein Kasten die geänderten Tage auf: du kannst die Änderungsnachricht kopieren oder das passende Plakat erstellen.</li>
</ul>
<h2 id="members">5. Neuzugänge und Austritte</h2>
<ul>
<li><strong>Neues Mitglied</strong>: Tab <kbd>Mitglieder</kbd> → <em>Mitglied hinzufügen</em>. Es wird am Ende der Rotation eingereiht.</li>
<li><strong>Austritt</strong>: <kbd>Entfernen</kbd> in seiner Zeile. Es wandert mit seinem Verlauf zu <em>Ehemalige Mitglieder</em>; <kbd>Wieder aufnehmen</kbd> nimmt es wieder in die Rotation auf, wenn es zurückkommt.</li>
<li><strong>Verlauf eines Spielers</strong>: gib seinen Namen in die Suche im Tab Mitglieder ein, um seine Einsätze und nächsten Einsätze zu sehen.</li>
<li>Vergangene Tage sind festgeschrieben: eine Änderung der Liste ändert nie, was schon passiert ist.</li>
</ul>
<h2 id="rules">5a. Ränge, Regeln, Strafen, Screenshots und Widget</h2>
<ul>
<li><strong>Ränge und Regeln</strong>: stelle den Rang jedes Mitglieds (R1 bis R5) im Tab <kbd>Mitglieder</kbd> ein, dann unter <kbd>Einstellungen</kbd> → <em>Rotationsregeln</em> die Rolle Zugführer und/oder VIP auf bestimmte Ränge beschränken (zum Beispiel R4 und R5).</li>
<li><strong>Von Einsätzen ausschließen</strong>: das Mitglied bleibt in der Liste, wird aber nicht mehr eingeplant. <kbd>Wieder einplanen</kbd> reiht es am Ende der Rotation wieder ein.</li>
<li><strong>Verfallener Einsatz</strong>: an einem Tag <kbd>Vertreten</kbd> → <em>Aus dem Einsatz nehmen, ohne Neuplanung</em>. Sein Einsatz zählt als erledigt, der Nächste rückt nach.</li>
<li><strong>Runde nicht gemacht</strong>: Wenn ein Mitglied seine Runde ohne eigene Schuld nicht machen konnte (zum Beispiel ein VIP, der nicht rechtzeitig gesetzt wurde), <kbd>Vertreten</kbd> → <em>Runde nicht gemacht, später nachholen</em>. Der Platz bleibt an diesem Tag leer, und das Mitglied bekommt nach den nächsten 7 Tagen eine Runde in derselben Rolle zurück: Der bereits angekündigte Plan und die Karte ändern sich nicht.</li>
<li><strong>Nicht erschienen</strong>: an einem vergangenen Tag <kbd>Vertreten</kbd> → <em>Melden: nicht erschienen</em>. Der Zähler erscheint in der Mitgliederliste und im Verlauf.</li>
<li><strong>Import aus Screenshots</strong>: Tab <kbd>Mitglieder</kbd> → Screenshots der Mitgliederliste aus dem Spiel wählen. Namen (und Ränge) werden gelesen und ins Textfeld eingefügt: prüfe sie immer, der R5, der im Spiel getrennt oben steht, wird oft nicht erkannt.</li>
<li><strong>Android-Widget</strong>: Startbildschirm lange drücken → <em>Widgets</em> → Railly. Es zeigt die Züge des Tages, aktualisiert sich einmal täglich und beim Öffnen der App: es verbraucht fast keinen Akku.</li>
</ul>
<h2 id="share">6. Nachrichten, Plakate und Kalender</h2>
<ul>
<li><strong>Nachrichten</strong>: Tab <kbd>Teilen</kbd> → Nachricht eines Tages oder <kbd>Die nächsten 7 Tage kopieren</kbd>.</li>
<li><strong>Plakate</strong>: Bildkarte des Tages, gewählter Tag, 7 Tage, ganzer Zyklus oder letzte Änderungen. Wähle Inhalt und Theme, dann lade das Bild herunter oder kopiere es.</li>
<li><strong>Kalender (.ics)</strong>: der Allianz-Kalender (30 Tage) oder der Kalender eines Mitglieds mit seinen Einsätzen. Schick ihn privat: einmal auf dem Telefon geöffnet, wird es vor jedem Einsatz erinnert.</li>
</ul>
<h2 id="custom">7. Anpassen</h2>
<ul>
<li><strong>Logo der Allianz</strong>: <kbd>Einstellungen</kbd> → <em>Allianz</em>. Wähle ein fertiges Logo, das mit den Buchstaben deiner Allianz, oder importiere dein Bild (am besten quadratisch). Es erscheint im Kopfbereich und auf Plakaten.</li>
<li><strong>Themes</strong>: App und Plakate wechseln ihre Farben je nach Saison (Weihnachten, Halloween, Sommer…). Unter <em>Saison-Themes</em> kannst du ein festes Theme wählen und Animationen ausschalten.</li>
<li><strong>Eigenes Theme</strong> für Plakate: Tab Teilen → <em>Eigenes Theme</em> (Farben, Titel, Muster, Logofarben).</li>
</ul>
<h2 id="backup">8. Sicherung und Übergabe</h2>
<ul>
<li>Deine Daten bleiben auf deinem Gerät. <strong>Auf Android</strong> speichert Railly jede Woche eine automatische Sicherung in <em>Downloads › Railly</em> und behält die letzten 4. <strong>Auf iPhone und Computer</strong> erscheint jede Woche eine Erinnerung: tippe auf <kbd>Jetzt sichern</kbd>.</li>
<li>Du kannst jederzeit sichern: <kbd>Vollständige Sicherung (.json)</kbd> im Tab Teilen. Kopiere die Datei ab und zu außerhalb des Telefons (Computer, Cloud).</li>
<li><strong>Telefon wechseln</strong>: installiere Railly auf dem neuen Telefon und nutze <em>Sicherung wiederherstellen</em> mit deiner .json-Datei.</li>
<li><strong>An einen anderen Offizier übergeben</strong> (Urlaub, Austritt): schick ihm deine Sicherung, er stellt sie bei sich wieder her. Bei deiner Rückkehr schickt er dir seine.</li>
</ul>
<h2 id="updates">9. Updates und Sprache</h2>
<p>Die App aktualisiert sich beim Start von selbst, ohne Datenverlust. Die Neuerungen stehen unter <a href="nouveautes.html">Neuigkeiten</a>. Um Neues vor allen anderen zu testen: <kbd>Einstellungen</kbd> → <em>Benachrichtigungen</em> → <em>Update-Kanal</em> → Beta.</p>
<p>Railly folgt der Sprache deines Telefons (Deutsch, Englisch, Spanisch, Italienisch, Portugiesisch oder Französisch). Unter <kbd>Einstellungen</kbd> → <em>Sprache</em> kannst du die Sprache der App ändern und eine andere Sprache für Nachrichten, Bildkarten und Erinnerungen wählen, praktisch für eine internationale Allianz.</p>
<h2 id="faq">10. Häufige Fragen</h2>
<h3>Wie lange dauert ein Zyklus?</h3>
<p>Die Hälfte der Mitgliederzahl, in Tagen: jeden Tag sind 2 Zugführer und 2 VIPs dran. Bei 80 Mitgliedern dauert ein Zyklus 40 Tage.</p>
<h3>Warum ist der erste VIP nicht der Erste der Liste?</h3>
<p>Die VIPs folgen derselben Reihenfolge wie die Zugführer, um eine halbe Liste versetzt. So ist niemand im selben Zeitraum Zugführer und VIP, und es sind immer 4 verschiedene Personen pro Tag.</p>
<h3>Brauche ich mein Spielkonto?</h3>
<p>Nein. Railly verbindet sich nicht mit dem Spiel und fragt nie nach Zugangsdaten.</p>
<h3>Ein Problem oder eine Idee?</h3>
<p>In der App: <kbd>Einstellungen</kbd> → <em>Über</em> → <em>Kontakt und Fehlermeldung</em>.</p>
""",
"it": """
<h1 style="font-size:44px">Guida all'uso</h1>
<p class="meta">Tutto quello che serve per gestire i treni della tua alleanza con Railly.</p>
<ol class="toc">
<li><a href="#start">Iniziare in 5 minuti</a></li><li><a href="#daily">Ogni giorno</a></li><li><a href="#absences">Assenze</a></li>
<li><a href="#replace">Sostituire un giocatore, modificare un giorno</a></li><li><a href="#members">Arrivi e partenze</a></li><li><a href="#share">Messaggi, locandine e calendari</a></li>
<li><a href="#custom">Personalizzare</a></li><li><a href="#backup">Backup e passaggio di consegne</a></li><li><a href="#updates">Aggiornamenti e lingua</a></li><li><a href="#faq">Domande frequenti</a></li>
</ol>
<h2 id="start">1. Iniziare in 5 minuti</h2>
<ol>
<li><strong>Nome dell'alleanza</strong>: al primo avvio, inserisci il nome o la sigla della tua alleanza e tocca <kbd>Conferma</kbd>. Compare nel titolo, nei messaggi, nelle schede e nei promemoria.</li>
<li><strong>Lista dei membri</strong>: scheda <kbd>Membri</kbd> → <em>Importa una lista</em>. Incolla un nome per riga, o scegli un file CSV (nome ; rango ; potenza). Tocca <kbd>Anteprima</kbd>, controlla e importa.</li>
<li><strong>Ordine dei turni</strong>: l'ordine della lista è l'ordine dei conducenti. Cambialo con le frecce <kbd>↑</kbd> <kbd>↓</kbd>, oppure usa <kbd>Mescola l'ordine</kbd>.</li>
<li><strong>Data di inizio</strong>: scheda <kbd>Impostazioni</kbd> → <em>Data di inizio</em>, poi <kbd>Salva</kbd>. Compare il programma del ciclo completo.</li>
<li><strong>Orari (facoltativi)</strong>: indica l'ora dei treni 1 e 2 se la tua alleanza ha orari fissi, e l'ora del promemoria giornaliero.</li>
</ol>
<h2 id="daily">2. Ogni giorno</h2>
<ul>
<li>La scheda <kbd>Programma</kbd> mostra i treni del giorno: conducente e VIP di ogni treno.</li>
<li><kbd>Copia il messaggio di oggi</kbd>: un testo pronto da incollare nella chat dell'alleanza o su Discord.</li>
<li><kbd>Copia la scheda di oggi</kbd>: un'immagine quadrata del giorno. Su Android viene anche salvata nell'album: nel gioco, aggiungila alla chat con il tasto «+».</li>
<li><kbd>Scheda della settimana</kbd>: i prossimi 7 giorni in una sola immagine, da inviare nella chat del gioco al posto del messaggio di testo, spesso troppo lungo.</li>
<li>Su Android, una notifica ti ricorda i treni ogni giorno, all'ora scelta nelle Impostazioni.</li>
</ul>
<h2 id="absences">3. Assenze</h2>
<p>Scheda <kbd>Assenze</kbd>: scegli il membro, le date <em>Dal</em> e <em>Al</em>, un motivo se vuoi, poi <kbd>Aggiungi</kbd>. Il membro viene saltato durante l'assenza, mantiene il suo posto e passa appena rientra. Gli altri avanzano di un posto.</p>
<h2 id="replace">4. Sostituire un giocatore, modificare un giorno</h2>
<ul>
<li><strong>Sostituire</strong>: nel giorno del programma, tocca <kbd>Sostituisci</kbd>. Con lo <em>Scambio di turni</em>, i due giocatori si scambiano i turni. Con la <em>Sostituzione semplice</em>, il sostituto gioca quel giorno e la rotazione degli altri non cambia.</li>
<li><strong>Modificare</strong>: <kbd>Modifica</kbd> permette di scegliere a mano le 4 persone di un giorno. <kbd>Torna automatico</kbd> annulla la modifica.</li>
<li>Dopo una modifica, un riquadro elenca i giorni cambiati: puoi copiare il messaggio delle modifiche o creare la locandina corrispondente.</li>
</ul>
<h2 id="members">5. Arrivi e partenze</h2>
<ul>
<li><strong>Nuovo membro</strong>: scheda <kbd>Membri</kbd> → <em>Aggiungi un membro</em>. Viene aggiunto in fondo alla rotazione.</li>
<li><strong>Partenza</strong>: <kbd>Togli</kbd> sulla sua riga. Passa tra gli <em>Ex membri</em> con il suo storico; <kbd>Reintegra</kbd> lo rimette nella rotazione se ritorna.</li>
<li><strong>Storico di un giocatore</strong>: scrivi il suo nome nella ricerca della scheda Membri per vedere i suoi turni e i prossimi.</li>
<li>I giorni passati sono bloccati: modificare la lista non cambia mai ciò che è già successo.</li>
</ul>
<h2 id="rules">5 bis. Ranghi, regole, sanzioni, screenshot e widget</h2>
<ul>
<li><strong>Ranghi e regole</strong>: imposta il rango di ogni membro (da R1 a R5) nella scheda <kbd>Membri</kbd>, poi <kbd>Impostazioni</kbd> → <em>Regole di rotazione</em> per riservare il ruolo di conducente e/o di VIP ad alcuni ranghi (per esempio R4 e R5).</li>
<li><strong>Escludere dai turni</strong>: il membro resta nella lista ma non viene più programmato. <kbd>Rimetti nei turni</kbd> lo rimette in fondo alla rotazione.</li>
<li><strong>Turno perso</strong>: su un giorno, <kbd>Sostituisci</kbd> → <em>Togli dal turno, senza riprogrammarlo</em>. Il suo turno conta come fatto e il successivo prende il posto.</li>
<li><strong>Turno non svolto</strong>: se un membro non ha potuto fare il suo turno senza colpa (un VIP non assegnato in tempo, per esempio), <kbd>Sostituisci</kbd> → <em>Turno non svolto, da restituire più tardi</em>. Il posto resta vuoto quel giorno e riavrà un turno nello stesso ruolo dopo i prossimi 7 giorni: il programma e la scheda già annunciati non cambiano.</li>
<li><strong>Non si è presentato</strong>: su un giorno passato, <kbd>Sostituisci</kbd> → <em>Segnala: non si è presentato</em>. Il contatore compare nella lista dei membri e nello storico.</li>
<li><strong>Importazione da screenshot</strong>: scheda <kbd>Membri</kbd> → scegli gli screenshot della lista dei membri del gioco. I nomi (e i ranghi) vengono letti e aggiunti alla casella di testo: controllali sempre, l'R5 mostrato a parte in alto nel gioco spesso non viene letto.</li>
<li><strong>Widget Android</strong>: pressione lunga sulla schermata Home → <em>Widget</em> → Railly. Mostra i treni del giorno, si aggiorna una volta al giorno e quando apri l'app: non consuma quasi batteria.</li>
</ul>
<h2 id="share">6. Messaggi, locandine e calendari</h2>
<ul>
<li><strong>Messaggi</strong>: scheda <kbd>Condividi</kbd> → messaggio di un giorno o <kbd>Copia i prossimi 7 giorni</kbd>.</li>
<li><strong>Locandine</strong>: scheda del giorno, giorno scelto, 7 giorni, ciclo completo o ultime modifiche. Scegli contenuto e tema, poi scarica o copia l'immagine.</li>
<li><strong>Calendari (.ics)</strong>: il calendario dell'alleanza (30 giorni), o quello di un solo membro con i suoi turni. Invialo in privato: una volta aperto sul telefono, riceve un promemoria prima di ogni turno.</li>
</ul>
<h2 id="custom">7. Personalizzare</h2>
<ul>
<li><strong>Logo dell'alleanza</strong>: <kbd>Impostazioni</kbd> → <em>Alleanza</em>. Scegli un logo pronto, quello con le lettere della tua alleanza, o importa la tua immagine (meglio quadrata). Compare nell'intestazione e sulle locandine.</li>
<li><strong>Temi</strong>: l'app e le locandine cambiano colori in base alla stagione (Natale, Halloween, estate…). In <em>Temi stagionali</em> puoi scegliere un tema fisso e togliere le animazioni.</li>
<li><strong>Tema personalizzato</strong> per le locandine: scheda Condividi → <em>Tema personalizzato</em> (colori, titolo, motivo, colori del logo).</li>
</ul>
<h2 id="backup">8. Backup e passaggio di consegne</h2>
<ul>
<li>I tuoi dati restano sul tuo dispositivo. <strong>Su Android</strong>, Railly salva un backup automatico ogni settimana in <em>Download › Railly</em> e tiene gli ultimi 4. <strong>Su iPhone e computer</strong>, ogni settimana compare un promemoria: tocca <kbd>Fai il backup ora</kbd>.</li>
<li>Puoi fare un backup in qualsiasi momento: <kbd>Backup completo (.json)</kbd> nella scheda Condividi. Ogni tanto copia il file fuori dal telefono (computer, cloud).</li>
<li><strong>Cambiare telefono</strong>: installa Railly sul nuovo, poi <em>Ripristina un backup</em> con il tuo file .json.</li>
<li><strong>Passare le consegne a un altro ufficiale</strong> (vacanze, partenza): inviagli il tuo backup, lui lo ripristina. Al tuo ritorno, ti invia il suo.</li>
</ul>
<h2 id="updates">9. Aggiornamenti e lingua</h2>
<p>L'app si aggiorna da sola all'avvio, senza perdere i dati. Le novità sono elencate in <a href="nouveautes.html">Novità</a>. Per provare le novità prima di tutti: <kbd>Impostazioni</kbd> → <em>Notifiche</em> → <em>Canale di aggiornamento</em> → Beta.</p>
<p>Railly segue la lingua del telefono (italiano, inglese, spagnolo, tedesco, portoghese o francese). In <kbd>Impostazioni</kbd> → <em>Lingua</em> puoi cambiare la lingua dell'app e sceglierne un'altra per messaggi, schede e promemoria, utile per un'alleanza internazionale.</p>
<h2 id="faq">10. Domande frequenti</h2>
<h3>Quanto dura un ciclo?</h3>
<p>Metà del numero di membri, in giorni: ogni giorno passano 2 conducenti e 2 VIP. Con 80 membri, un ciclo dura 40 giorni.</p>
<h3>Perché il primo VIP non è il primo della lista?</h3>
<p>I VIP seguono lo stesso ordine dei conducenti, spostato di mezza lista. Così nessuno è conducente e VIP nello stesso periodo, e ci sono sempre 4 persone diverse al giorno.</p>
<h3>Serve il mio account di gioco?</h3>
<p>No. Railly non si collega al gioco e non chiede mai credenziali.</p>
<h3>Un problema o un'idea?</h3>
<p>Nell'app: <kbd>Impostazioni</kbd> → <em>Informazioni</em> → <em>Contatti e segnalazioni</em>.</p>
""",
"pt": """
<h1 style="font-size:44px">Guia de uso</h1>
<p class="meta">Tudo o que você precisa para gerenciar os trens da sua aliança com o Railly.</p>
<ol class="toc">
<li><a href="#start">Começar em 5 minutos</a></li><li><a href="#daily">No dia a dia</a></li><li><a href="#absences">Ausências</a></li>
<li><a href="#replace">Substituir um jogador, editar um dia</a></li><li><a href="#members">Entradas e saídas</a></li><li><a href="#share">Mensagens, pôsteres e calendários</a></li>
<li><a href="#custom">Personalizar</a></li><li><a href="#backup">Backup e passagem de bastão</a></li><li><a href="#updates">Atualizações e idioma</a></li><li><a href="#faq">Perguntas frequentes</a></li>
</ol>
<h2 id="start">1. Começar em 5 minutos</h2>
<ol>
<li><strong>Nome da aliança</strong>: na primeira abertura, informe o nome ou a tag da sua aliança e toque em <kbd>Confirmar</kbd>. Ele aparece no título, nas mensagens, cartões e lembretes.</li>
<li><strong>Lista de membros</strong>: aba <kbd>Membros</kbd> → <em>Importar uma lista</em>. Cole um nome por linha, ou escolha um arquivo CSV (nome ; cargo ; poder). Toque em <kbd>Pré-visualizar</kbd>, confira e importe.</li>
<li><strong>Ordem dos turnos</strong>: a ordem da lista é a ordem dos condutores. Mude com as setas <kbd>↑</kbd> <kbd>↓</kbd>, ou use <kbd>Misturar a ordem</kbd>.</li>
<li><strong>Data de início</strong>: aba <kbd>Configurações</kbd> → <em>Data de início</em>, depois <kbd>Salvar</kbd>. A escala do ciclo completo aparece.</li>
<li><strong>Horários (opcional)</strong>: informe a hora dos trens 1 e 2 se sua aliança tem horários fixos, e a hora do lembrete diário.</li>
</ol>
<h2 id="daily">2. No dia a dia</h2>
<ul>
<li>A aba <kbd>Escala</kbd> mostra os trens do dia: condutor e VIP de cada trem.</li>
<li><kbd>Copiar a mensagem de hoje</kbd>: um texto pronto para colar no chat da aliança ou no Discord.</li>
<li><kbd>Copiar o cartão de hoje</kbd>: uma imagem quadrada do dia. No Android ela também é salva no álbum: no jogo, adicione ao chat com o botão “+”.</li>
<li><kbd>Cartão da semana</kbd>: os próximos 7 dias em uma só imagem, para enviar no chat do jogo no lugar da mensagem de texto, muitas vezes longa demais.</li>
<li>No Android, uma notificação lembra os trens todo dia, no horário escolhido em Configurações.</li>
</ul>
<h2 id="absences">3. Ausências</h2>
<p>Aba <kbd>Ausências</kbd>: escolha o membro, as datas <em>De</em> e <em>Até</em>, um motivo se quiser, e toque em <kbd>Adicionar</kbd>. O membro é pulado durante a ausência, mantém o lugar e passa assim que volta. Os outros avançam uma posição.</p>
<h2 id="replace">4. Substituir um jogador, editar um dia</h2>
<ul>
<li><strong>Substituir</strong>: no dia da escala, toque em <kbd>Substituir</kbd>. Com a <em>Troca de turnos</em>, os dois jogadores trocam os turnos. Com a <em>Substituição simples</em>, o substituto joga nesse dia e o rodízio dos outros não muda.</li>
<li><strong>Editar</strong>: <kbd>Editar</kbd> permite escolher à mão as 4 pessoas de um dia. <kbd>Voltar ao automático</kbd> desfaz a mudança.</li>
<li>Depois de uma mudança, um quadro lista os dias alterados: você pode copiar a mensagem de mudanças ou criar o pôster correspondente.</li>
</ul>
<h2 id="members">5. Entradas e saídas</h2>
<ul>
<li><strong>Novo membro</strong>: aba <kbd>Membros</kbd> → <em>Adicionar um membro</em>. Ele entra no fim do rodízio.</li>
<li><strong>Saída</strong>: <kbd>Remover</kbd> na linha dele. Ele vai para <em>Ex-membros</em> com o histórico; <kbd>Reintegrar</kbd> o coloca de volta no rodízio se ele voltar.</li>
<li><strong>Histórico de um jogador</strong>: digite o nome na busca da aba Membros para ver os turnos dele e os próximos.</li>
<li>Os dias passados ficam travados: mudar a lista nunca altera o que já aconteceu.</li>
</ul>
<h2 id="rules">5 bis. Cargos, regras, punições, capturas e widget</h2>
<ul>
<li><strong>Cargos e regras</strong>: defina o cargo de cada membro (R1 a R5) na aba <kbd>Membros</kbd>, depois <kbd>Configurações</kbd> → <em>Regras de rodízio</em> para reservar o papel de condutor e/ou VIP a alguns cargos (por exemplo R4 e R5).</li>
<li><strong>Excluir dos turnos</strong>: o membro continua na lista mas não é mais escalado. <kbd>Voltar aos turnos</kbd> o coloca de novo no fim do rodízio.</li>
<li><strong>Turno perdido</strong>: em um dia, <kbd>Substituir</kbd> → <em>Tirar do turno, sem reagendar</em>. O turno dele conta como feito e o próximo assume o lugar.</li>
<li><strong>Turno não realizado</strong>: se um membro não pôde fazer seu turno sem culpa (um VIP não definido a tempo, por exemplo), <kbd>Substituir</kbd> → <em>Turno não realizado, devolver mais tarde</em>. O lugar fica vazio nesse dia e ele recupera um turno na mesma função depois dos próximos 7 dias: o planejamento e o cartão já anunciados não mudam.</li>
<li><strong>Não compareceu</strong>: em um dia passado, <kbd>Substituir</kbd> → <em>Informar: não compareceu</em>. O contador aparece na lista de membros e no histórico.</li>
<li><strong>Importar por capturas</strong>: aba <kbd>Membros</kbd> → escolha capturas da lista de membros do jogo. Os nomes (e cargos) são lidos e adicionados à caixa de texto: confira sempre, o R5 mostrado à parte no topo do jogo muitas vezes não é lido.</li>
<li><strong>Widget Android</strong>: toque longo na tela de início → <em>Widgets</em> → Railly. Mostra os trens do dia, atualiza uma vez por dia e quando você abre o app: quase não gasta bateria.</li>
</ul>
<h2 id="share">6. Mensagens, pôsteres e calendários</h2>
<ul>
<li><strong>Mensagens</strong>: aba <kbd>Compartilhar</kbd> → mensagem de um dia ou <kbd>Copiar os próximos 7 dias</kbd>.</li>
<li><strong>Pôsteres</strong>: cartão do dia, dia escolhido, 7 dias, ciclo completo ou últimas mudanças. Escolha o conteúdo e o tema, depois baixe ou copie a imagem.</li>
<li><strong>Calendários (.ics)</strong>: o calendário da aliança (30 dias), ou o de um membro com os turnos dele. Envie no privado: depois de aberto no celular, ele recebe um lembrete antes de cada turno.</li>
</ul>
<h2 id="custom">7. Personalizar</h2>
<ul>
<li><strong>Logo da aliança</strong>: <kbd>Configurações</kbd> → <em>Aliança</em>. Escolha um logo pronto, o das letras da sua aliança, ou importe sua imagem (de preferência quadrada). Ele aparece no cabeçalho e nos pôsteres.</li>
<li><strong>Temas</strong>: o app e os pôsteres mudam de cor conforme a temporada (Natal, Halloween, verão…). Em <em>Temas de temporada</em> você pode escolher um tema fixo e desligar as animações.</li>
<li><strong>Tema personalizado</strong> para os pôsteres: aba Compartilhar → <em>Tema personalizado</em> (cores, título, padrão, cores do logo).</li>
</ul>
<h2 id="backup">8. Backup e passagem de bastão</h2>
<ul>
<li>Seus dados ficam no seu aparelho. <strong>No Android</strong>, o Railly salva um backup automático toda semana em <em>Downloads › Railly</em> e guarda os 4 últimos. <strong>No iPhone e no computador</strong>, um lembrete aparece toda semana: toque em <kbd>Fazer backup agora</kbd>.</li>
<li>Você pode fazer backup a qualquer momento: <kbd>Backup completo (.json)</kbd> na aba Compartilhar. De vez em quando, copie o arquivo para fora do celular (computador, nuvem).</li>
<li><strong>Trocar de celular</strong>: instale o Railly no novo e use <em>Restaurar um backup</em> com seu arquivo .json.</li>
<li><strong>Passar o bastão a outro oficial</strong> (férias, saída): envie seu backup, ele restaura. Na volta, ele te envia o dele.</li>
</ul>
<h2 id="updates">9. Atualizações e idioma</h2>
<p>O app se atualiza sozinho ao abrir, sem perder dados. As novidades estão em <a href="nouveautes.html">Novidades</a>. Para testar as novidades antes de todo mundo: <kbd>Configurações</kbd> → <em>Notificações</em> → <em>Canal de atualização</em> → Beta.</p>
<p>O Railly segue o idioma do celular (português, inglês, espanhol, alemão, italiano ou francês). Em <kbd>Configurações</kbd> → <em>Idioma</em> você pode mudar o idioma do app e escolher outro para as mensagens, cartões e lembretes, útil para uma aliança internacional.</p>
<h2 id="faq">10. Perguntas frequentes</h2>
<h3>Quanto dura um ciclo?</h3>
<p>Metade do número de membros, em dias: todo dia passam 2 condutores e 2 VIPs. Com 80 membros, um ciclo dura 40 dias.</p>
<h3>Por que o primeiro VIP não é o primeiro da lista?</h3>
<p>Os VIPs seguem a mesma ordem dos condutores, deslocada meia lista. Assim ninguém é condutor e VIP no mesmo período, e sempre há 4 pessoas diferentes por dia.</p>
<h3>Preciso da minha conta do jogo?</h3>
<p>Não. O Railly não se conecta ao jogo e nunca pede login.</p>
<h3>Um problema ou uma ideia?</h3>
<p>No app: <kbd>Configurações</kbd> → <em>Sobre</em> → <em>Contato e problemas</em>.</p>
""",
}
