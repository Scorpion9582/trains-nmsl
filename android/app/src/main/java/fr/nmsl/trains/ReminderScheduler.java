package fr.nmsl.trains;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Build;

import org.json.JSONArray;
import org.json.JSONObject;

import java.util.HashSet;
import java.util.Set;

/** Programme les rappels reçus de la page (AlarmManager) et les garde pour un redémarrage. */
final class ReminderScheduler {

    static final String PREFS = "trains_nmsl";
    static final String KEY_JSON = "reminders_json";
    private static final String KEY_CODES = "reminder_codes";
    private static final int MAX = 120;

    private ReminderScheduler() { }

    private static PendingIntent intentFor(Context ctx, int code, String title, String body) {
        Intent i = new Intent(ctx, ReminderReceiver.class);
        i.setAction("fr.nmsl.trains.REMINDER." + code);
        if (title != null) i.putExtra(ReminderReceiver.EXTRA_TITLE, title);
        if (body != null) i.putExtra(ReminderReceiver.EXTRA_BODY, body);
        i.putExtra(ReminderReceiver.EXTRA_ID, code);
        return PendingIntent.getBroadcast(ctx, code, i,
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
    }

    static synchronized void reschedule(Context ctx) {
        SharedPreferences p = ctx.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
        AlarmManager am = (AlarmManager) ctx.getSystemService(Context.ALARM_SERVICE);
        if (am == null) return;

        // 1. Annule les rappels déjà programmés
        for (String c : p.getStringSet(KEY_CODES, new HashSet<>())) {
            try {
                int code = Integer.parseInt(c);
                PendingIntent pi = intentFor(ctx, code, null, null);
                am.cancel(pi);
                pi.cancel();
            } catch (NumberFormatException ignored) { }
        }

        // 2. Programme les rappels à venir
        Set<String> codes = new HashSet<>();
        long now = System.currentTimeMillis();
        boolean exact = Build.VERSION.SDK_INT < 31 || am.canScheduleExactAlarms();
        try {
            JSONArray arr = new JSONArray(p.getString(KEY_JSON, "[]"));
            for (int i = 0; i < arr.length() && codes.size() < MAX; i++) {
                JSONObject o = arr.optJSONObject(i);
                if (o == null) continue;
                long at = o.optLong("at", 0);
                if (at <= now) continue;
                String id = o.optString("id", String.valueOf(at));
                int code = id.hashCode() & 0x7fffffff;
                PendingIntent pi = intentFor(ctx, code, o.optString("title", "Trains NMSL"), o.optString("body", ""));
                try {
                    if (exact && Build.VERSION.SDK_INT >= 23) {
                        am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, pi);
                    } else if (Build.VERSION.SDK_INT >= 23) {
                        am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, pi);
                    } else {
                        am.set(AlarmManager.RTC_WAKEUP, at, pi);
                    }
                } catch (SecurityException se) {
                    am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, pi);
                }
                codes.add(String.valueOf(code));
            }
        } catch (Exception ignored) { }
        p.edit().putStringSet(KEY_CODES, codes).apply();
    }
}
