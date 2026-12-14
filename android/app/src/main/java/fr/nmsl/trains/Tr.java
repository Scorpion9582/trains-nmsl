package fr.nmsl.trains;

import android.content.Context;

import java.util.HashMap;
import java.util.Locale;
import java.util.Map;

/** Traductions des quelques textes natifs (toasts). La langue est celle choisie dans l'appli, sinon celle du téléphone. */
final class Tr {
    private static final String[] LANGS = {"en", "es", "de", "it", "pt"};
    private static final Map<String, String[]> M = new HashMap<>();

    private static void p(String fr, String en, String es, String de, String it, String pt) {
        M.put(fr, new String[]{en, es, de, it, pt});
    }

    static {
        p("Enregistré dans Téléchargements : ", "Saved to Downloads: ", "Guardado en Descargas: ", "In Downloads gespeichert: ", "Salvato in Download: ", "Salvo em Downloads: ");
        p("Enregistrement impossible : ", "Saving failed: ", "No se pudo guardar: ", "Speichern nicht möglich: ", "Salvataggio impossibile: ", "Não foi possível salvar: ");
        p("Partager la vignette", "Share card", "Compartir la tarjeta", "Bildkarte teilen", "Condividi la scheda", "Compartilhar o cartão");
        p("Partage de l'image impossible", "Can't share the image", "No se puede compartir la imagen", "Bild kann nicht geteilt werden", "Impossibile condividere l'immagine", "Não foi possível compartilhar a imagem");
        p("Vignette copiée", "Card copied", "Tarjeta copiada", "Bildkarte kopiert", "Scheda copiata", "Cartão copiado");
        p("Copie de l'image impossible", "Can't copy the image", "No se puede copiar la imagen", "Bild kann nicht kopiert werden", "Impossibile copiare l'immagine", "Não foi possível copiar a imagem");
        p("Image enregistrée dans la galerie (Trains NMSL)", "Image saved to the gallery (Trains NMSL)", "Imagen guardada en la galería (Trains NMSL)", "Bild in der Galerie gespeichert (Trains NMSL)", "Immagine salvata nella galleria (Trains NMSL)", "Imagem salva na galeria (Trains NMSL)");
        p("Enregistrement de l'image impossible", "Can't save the image", "No se puede guardar la imagen", "Bild kann nicht gespeichert werden", "Impossibile salvare l'immagine", "Não foi possível salvar a imagem");
        p("Partager le message", "Share message", "Compartir el mensaje", "Nachricht teilen", "Condividi il messaggio", "Compartilhar a mensagem");
        p("Choisir un fichier", "Choose a file", "Elegir un archivo", "Datei wählen", "Scegli un file", "Escolher um arquivo");
        p("Appli mise à jour", "App updated", "App actualizada", "App aktualisiert", "App aggiornata", "App atualizado");
        p("Mise à jour prête : elle s'appliquera au prochain lancement", "Update ready: it will apply at next launch", "Actualización lista: se aplicará la próxima vez que abras la app", "Update bereit: es wird beim nächsten Start angewendet", "Aggiornamento pronto: verrà applicato al prossimo avvio", "Atualização pronta: será aplicada na próxima abertura");
        p("Passage en bêta : téléchargement…", "Switching to beta: downloading…", "Cambio a beta: descargando…", "Wechsel zur Beta: wird geladen…", "Passaggio alla beta: download…", "Mudando para beta: baixando…");
        p("Retour en version stable : téléchargement…", "Back to stable: downloading…", "Vuelta a la versión estable: descargando…", "Zurück zur stabilen Version: wird geladen…", "Ritorno alla versione stabile: download…", "Voltando à versão estável: baixando…");
        p("Version bêta chargée", "Beta version loaded", "Versión beta cargada", "Beta-Version geladen", "Versione beta caricata", "Versão beta carregada");
        p("Version stable chargée", "Stable version loaded", "Versión estable cargada", "Stabile Version geladen", "Versione stabile caricata", "Versão estável carregada");
        p("Ouvre Railly pour afficher les trains du jour.", "Open Railly to show today's trains.", "Abre Railly para ver los trenes de hoy.", "Öffne Railly, um die heutigen Züge anzuzeigen.", "Apri Railly per vedere i treni di oggi.", "Abra o Railly para ver os trens de hoje.");
        p("Rappels des trains", "Train reminders", "Avisos de los trenes", "Zug-Erinnerungen", "Promemoria dei treni", "Lembretes dos trens");
    }

    static String lang(Context c) {
        String l = c.getSharedPreferences("railly", Context.MODE_PRIVATE).getString("lang", "");
        if (l == null || l.isEmpty()) l = Locale.getDefault().getLanguage();
        return l;
    }

    static String t(Context c, String fr) {
        String l = lang(c);
        if ("fr".equals(l)) return fr;
        String[] v = M.get(fr);
        if (v == null) return fr;
        for (int i = 0; i < LANGS.length; i++) if (LANGS[i].equals(l)) return v[i];
        return v[0]; // langue non prise en charge : anglais
    }
}
