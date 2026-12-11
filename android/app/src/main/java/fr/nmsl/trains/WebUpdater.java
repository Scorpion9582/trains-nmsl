package fr.nmsl.trains;

import android.app.Activity;
import android.content.Context;
import android.os.Build;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.Arrays;

/**
 * Met à jour la page de l'appli sans réinstaller l'APK.
 * Au lancement, télécharge la dernière version publiée sur GitHub. Si elle est valide et différente,
 * elle est enregistrée dans le stockage privé de l'appli et servie à la place de celle de l'APK.
 * Sans réseau, ou si le téléchargement est invalide, la version précédente reste utilisée.
 * Les données (localStorage) ne sont pas touchées : l'adresse de la page ne change pas.
 */
final class WebUpdater {

    static final String UPDATE_URL =
            "https://raw.githubusercontent.com/Scorpion9582/trains-nmsl/main/web/index.html";
    /** Canal de test : nouvelles versions à vérifier avant leur diffusion à tout le monde. */
    static final String BETA_URL =
            "https://raw.githubusercontent.com/Scorpion9582/trains-nmsl/main/web/beta/index.html";

    static String channel(Context c) {
        return c.getSharedPreferences("web_updater", Context.MODE_PRIVATE).getString("channel", "stable");
    }

    static void setChannel(Context c, String ch) {
        c.getSharedPreferences("web_updater", Context.MODE_PRIVATE).edit()
                .putString("channel", "beta".equals(ch) ? "beta" : "stable").apply();
    }
    private static final int MAX_BYTES = 4 * 1024 * 1024;

    private WebUpdater() { }

    /** Page téléchargée, ou null si aucune mise à jour n'a encore été installée. */
    static File updatedPage(Context c) {
        File f = new File(new File(c.getFilesDir(), "www"), "index.html");
        return f.isFile() && f.length() > 0 ? f : null;
    }

    /**
     * Après installation d'un nouvel APK, la page qu'il contient est plus récente que l'ancienne copie
     * téléchargée : on supprime cette copie pour ne pas masquer la version de l'APK.
     */
    static void dropStaleCopy(Context c) {
        try {
            long code = Build.VERSION.SDK_INT >= 28
                    ? c.getPackageManager().getPackageInfo(c.getPackageName(), 0).getLongVersionCode()
                    : c.getPackageManager().getPackageInfo(c.getPackageName(), 0).versionCode;
            android.content.SharedPreferences p = c.getSharedPreferences("web_updater", Context.MODE_PRIVATE);
            if (p.getLong("apk", -1) != code) {
                File f = new File(new File(c.getFilesDir(), "www"), "index.html");
                if (f.exists()) f.delete();
                p.edit().putLong("apk", code).apply();
            }
        } catch (Exception ignored) { }
    }

    /** Lance la vérification en arrière-plan ; onUpdated est appelé sur le fil principal si une nouvelle version a été installée. */
    static void check(final Activity activity, final Runnable onUpdated) {
        new Thread(() -> {
            try {
                byte[] fresh = download("beta".equals(channel(activity)) ? BETA_URL : UPDATE_URL);
                if (!valid(fresh)) return;
                byte[] current = currentPage(activity);
                if (current != null && Arrays.equals(sha(fresh), sha(current))) return;
                File dir = new File(activity.getFilesDir(), "www");
                if (!dir.isDirectory() && !dir.mkdirs()) return;
                File tmp = new File(dir, "index.html.tmp");
                try (FileOutputStream os = new FileOutputStream(tmp)) { os.write(fresh); }
                File dest = new File(dir, "index.html");
                if (!tmp.renameTo(dest)) { tmp.delete(); return; }
                if (onUpdated != null) activity.runOnUiThread(onUpdated);
            } catch (Exception ignored) {
                // Pas de réseau ou erreur : on garde la version actuelle.
            }
        }, "web-updater").start();
    }

    private static byte[] download(String url) throws Exception {
        HttpURLConnection con = (HttpURLConnection) new URL(url + "?t=" + System.currentTimeMillis()).openConnection();
        con.setConnectTimeout(8000);
        con.setReadTimeout(15000);
        con.setUseCaches(false);
        try {
            if (con.getResponseCode() != 200) return null;
            try (InputStream in = con.getInputStream()) { return readAll(in); }
        } finally {
            con.disconnect();
        }
    }

    private static byte[] readAll(InputStream in) throws Exception {
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        byte[] buf = new byte[16384];
        int n;
        while ((n = in.read(buf)) > 0) {
            out.write(buf, 0, n);
            if (out.size() > MAX_BYTES) return null;
        }
        return out.toByteArray();
    }

    /** Refuse tout ce qui ne ressemble pas à une page Trains NMSL complète. */
    private static boolean valid(byte[] b) {
        if (b == null || b.length < 20000) return false;
        String s = new String(b, StandardCharsets.UTF_8);
        return s.startsWith("<!DOCTYPE html>")
                && (s.contains("name=\"train-manager-page\"") || s.contains("<title>Trains NMSL</title>"))
                && s.contains("AndroidBridge")
                && s.trim().endsWith("</html>");
    }

    private static byte[] currentPage(Context c) {
        try {
            File f = updatedPage(c);
            if (f != null) {
                try (InputStream in = new java.io.FileInputStream(f)) { return readAll(in); }
            }
            try (InputStream in = c.getAssets().open("www/index.html")) { return readAll(in); }
        } catch (Exception e) {
            return null;
        }
    }

    private static byte[] sha(byte[] b) throws Exception {
        return MessageDigest.getInstance("SHA-256").digest(b);
    }
}
