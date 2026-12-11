package fr.nmsl.trains;

import android.Manifest;
import android.content.ContentResolver;
import android.content.ContentValues;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.os.Build;
import android.os.Environment;
import android.provider.MediaStore;
import android.util.Base64;
import android.webkit.JavascriptInterface;
import android.widget.Toast;

import androidx.core.content.FileProvider;

import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStream;

/** Fonctions natives appelées par la page web via window.AndroidBridge. */
public class AndroidBridge {

    private final MainActivity activity;

    AndroidBridge(MainActivity activity) {
        this.activity = activity;
    }

    private static String safeName(String name) {
        String n = name == null ? "" : name.replaceAll("[\\\\/:*?\"<>|\\p{Cntrl}]", "").trim();
        if (n.isEmpty()) n = "trains-nmsl";
        return n.length() > 120 ? n.substring(0, 120) : n;
    }

    private void toast(final String msg) {
        activity.runOnUiThread(() -> Toast.makeText(activity, msg, Toast.LENGTH_LONG).show());
    }

    /** Canal de mise à jour de la page : "stable" ou "beta". */
    @JavascriptInterface
    public String getChannel() {
        return WebUpdater.channel(activity);
    }

    @JavascriptInterface
    public void setChannel(String channel) {
        WebUpdater.setChannel(activity, channel);
        activity.runOnUiThread(activity::refreshFromChannel);
        toast("beta".equals(channel) ? "Passage en bêta : téléchargement…" : "Retour en version stable : téléchargement…");
    }

    /** Version de l'APK installé, par ex. "1.2 (103)". */
    @JavascriptInterface
    public String appVersion() {
        try {
            android.content.pm.PackageInfo pi = activity.getPackageManager().getPackageInfo(activity.getPackageName(), 0);
            long code = Build.VERSION.SDK_INT >= 28 ? pi.getLongVersionCode() : pi.versionCode;
            return pi.versionName + " (" + code + ")";
        } catch (Exception e) {
            return "";
        }
    }

    @JavascriptInterface
    public boolean saveFile(String filename, String base64, String mime) {
        String name = safeName(filename);
        String type = (mime == null || mime.isEmpty()) ? "application/octet-stream" : mime;
        try {
            byte[] data = Base64.decode(base64, Base64.DEFAULT);
            if (Build.VERSION.SDK_INT >= 29) {
                ContentValues v = new ContentValues();
                v.put(MediaStore.MediaColumns.DISPLAY_NAME, name);
                v.put(MediaStore.MediaColumns.MIME_TYPE, type);
                v.put(MediaStore.MediaColumns.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS);
                ContentResolver cr = activity.getContentResolver();
                Uri uri = cr.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, v);
                if (uri == null) throw new IllegalStateException("insert");
                try (OutputStream os = cr.openOutputStream(uri)) {
                    if (os == null) throw new IllegalStateException("stream");
                    os.write(data);
                }
            } else {
                File dir = activity.getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS);
                if (dir == null) dir = activity.getFilesDir();
                if (!dir.exists() && !dir.mkdirs()) throw new IllegalStateException("mkdirs");
                try (FileOutputStream os = new FileOutputStream(new File(dir, name))) {
                    os.write(data);
                }
            }
            toast("Enregistré dans Téléchargements : " + name);
            return true;
        } catch (Exception e) {
            toast("Enregistrement impossible : " + name);
            return false;
        }
    }

    @JavascriptInterface
    public void shareImage(String filename, String base64png) {
        try {
            byte[] data = Base64.decode(base64png, Base64.DEFAULT);
            File dir = new File(activity.getCacheDir(), "shared");
            if (!dir.exists() && !dir.mkdirs()) throw new IllegalStateException("mkdirs");
            String name = safeName(filename);
            if (!name.toLowerCase().endsWith(".png")) name += ".png";
            File f = new File(dir, name);
            try (FileOutputStream os = new FileOutputStream(f)) {
                os.write(data);
            }
            final Uri uri = FileProvider.getUriForFile(activity,
                    activity.getPackageName() + ".fileprovider", f);
            final Intent send = new Intent(Intent.ACTION_SEND);
            send.setType("image/png");
            send.putExtra(Intent.EXTRA_STREAM, uri);
            send.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
            activity.runOnUiThread(() ->
                    activity.startActivity(Intent.createChooser(send, "Partager la vignette")));
        } catch (Exception e) {
            toast("Partage de l'image impossible");
        }
    }

    /** Copie l'image dans le presse-papiers (à coller dans Discord, WhatsApp, etc.). */
    @JavascriptInterface
    public boolean copyImage(String filename, String base64png) {
        try {
            File f = writeCache(filename, base64png);
            final Uri uri = FileProvider.getUriForFile(activity, activity.getPackageName() + ".fileprovider", f);
            activity.runOnUiThread(() -> {
                android.content.ClipboardManager cm = (android.content.ClipboardManager) activity.getSystemService(Context.CLIPBOARD_SERVICE);
                android.content.ClipData clip = android.content.ClipData.newUri(activity.getContentResolver(), "Vignette Trains NMSL", uri);
                cm.setPrimaryClip(clip);
                if (Build.VERSION.SDK_INT < 33) toast("Vignette copiée");
            });
            return true;
        } catch (Exception e) {
            toast("Copie de l'image impossible");
            return false;
        }
    }

    /** Enregistre l'image dans la galerie (dossier Pictures/Trains NMSL). */
    @JavascriptInterface
    public boolean saveImage(String filename, String base64png) {
        try {
            byte[] data = Base64.decode(base64png, Base64.DEFAULT);
            String name = safeName(filename);
            if (!name.toLowerCase().endsWith(".png")) name += ".png";
            if (Build.VERSION.SDK_INT >= 29) {
                ContentValues v = new ContentValues();
                v.put(MediaStore.Images.Media.DISPLAY_NAME, name);
                v.put(MediaStore.Images.Media.MIME_TYPE, "image/png");
                v.put(MediaStore.Images.Media.RELATIVE_PATH, Environment.DIRECTORY_PICTURES + "/Trains NMSL");
                ContentResolver cr = activity.getContentResolver();
                Uri uri = cr.insert(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, v);
                if (uri == null) throw new IllegalStateException("insert");
                try (OutputStream os = cr.openOutputStream(uri)) { os.write(data); }
            } else {
                File dir = new File(Environment.getExternalStoragePublicDirectory(Environment.DIRECTORY_PICTURES), "Trains NMSL");
                if (!dir.exists() && !dir.mkdirs()) throw new IllegalStateException("mkdirs");
                try (FileOutputStream os = new FileOutputStream(new File(dir, name))) { os.write(data); }
            }
            toast("Image enregistrée dans la galerie (Trains NMSL)");
            return true;
        } catch (Exception e) {
            toast("Enregistrement de l'image impossible");
            return false;
        }
    }

    private File writeCache(String filename, String base64png) throws Exception {
        byte[] data = Base64.decode(base64png, Base64.DEFAULT);
        File dir = new File(activity.getCacheDir(), "shared");
        if (!dir.exists() && !dir.mkdirs()) throw new IllegalStateException("mkdirs");
        String name = safeName(filename);
        if (!name.toLowerCase().endsWith(".png")) name += ".png";
        File f = new File(dir, name);
        try (FileOutputStream os = new FileOutputStream(f)) { os.write(data); }
        return f;
    }

    @JavascriptInterface
    public void shareText(String text) {
        final Intent send = new Intent(Intent.ACTION_SEND);
        send.setType("text/plain");
        send.putExtra(Intent.EXTRA_TEXT, text == null ? "" : text);
        activity.runOnUiThread(() ->
                activity.startActivity(Intent.createChooser(send, "Partager le message")));
    }

    @JavascriptInterface
    public void scheduleReminders(String json) {
        Context ctx = activity.getApplicationContext();
        SharedPreferences p = ctx.getSharedPreferences(ReminderScheduler.PREFS, Context.MODE_PRIVATE);
        p.edit().putString(ReminderScheduler.KEY_JSON, json == null ? "[]" : json).apply();
        ReminderScheduler.reschedule(ctx);
    }

    @JavascriptInterface
    public String notificationStatus() {
        if (Build.VERSION.SDK_INT < 33) {
            return NotificationHelper.enabled(activity) ? "granted" : "denied";
        }
        if (activity.checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS)
                == PackageManager.PERMISSION_GRANTED) {
            return NotificationHelper.enabled(activity) ? "granted" : "denied";
        }
        SharedPreferences p = activity.getSharedPreferences(ReminderScheduler.PREFS, Context.MODE_PRIVATE);
        boolean asked = p.getBoolean("asked_notif", false);
        if (asked && !activity.shouldShowRequestPermissionRationale(Manifest.permission.POST_NOTIFICATIONS)) {
            return "denied";
        }
        return "prompt";
    }

    @JavascriptInterface
    public void requestNotificationPermission() {
        activity.getSharedPreferences(ReminderScheduler.PREFS, Context.MODE_PRIVATE)
                .edit().putBoolean("asked_notif", true).apply();
        activity.runOnUiThread(activity::askNotificationPermission);
    }
}
