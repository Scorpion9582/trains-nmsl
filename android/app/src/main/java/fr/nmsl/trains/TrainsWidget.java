package fr.nmsl.trains;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.graphics.Color;
import android.view.View;
import android.widget.RemoteViews;

import org.json.JSONArray;
import org.json.JSONObject;

import java.text.SimpleDateFormat;
import java.util.Calendar;
import java.util.Date;
import java.util.Locale;

/**
 * Widget « trains du jour ». Il n'interroge rien et ne tourne pas en fond : il affiche les données
 * que l'appli lui transmet (7 prochains jours) et se met à jour une fois par jour, juste après minuit.
 */
public class TrainsWidget extends AppWidgetProvider {
    static final String PREFS = "railly";
    static final String KEY = "widget";

    static void save(Context c, String json) {
        c.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(KEY, json).apply();
        updateAll(c);
    }

    static void updateAll(Context c) {
        AppWidgetManager m = AppWidgetManager.getInstance(c);
        int[] ids = m.getAppWidgetIds(new ComponentName(c, TrainsWidget.class));
        if (ids == null || ids.length == 0) return;
        for (int id : ids) m.updateAppWidget(id, build(c));
        scheduleMidnight(c);
    }

    @Override
    public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
        for (int id : ids) m.updateAppWidget(id, build(c));
        scheduleMidnight(c);
    }

    @Override
    public void onReceive(Context c, Intent i) {
        super.onReceive(c, i);
        if ("fr.nmsl.trains.WIDGET_TICK".equals(i.getAction())) updateAll(c);
    }

    private static void scheduleMidnight(Context c) {
        AlarmManager am = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
        if (am == null) return;
        Calendar k = Calendar.getInstance();
        k.add(Calendar.DAY_OF_YEAR, 1);
        k.set(Calendar.HOUR_OF_DAY, 0);
        k.set(Calendar.MINUTE, 1);
        k.set(Calendar.SECOND, 0);
        Intent i = new Intent(c, TrainsWidget.class).setAction("fr.nmsl.trains.WIDGET_TICK");
        PendingIntent pi = PendingIntent.getBroadcast(c, 7001, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        am.set(AlarmManager.RTC, k.getTimeInMillis(), pi); // non exacte : aucun réveil forcé, économe en batterie
    }

    private static RemoteViews build(Context c) {
        RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.widget_trains);
        Intent open = new Intent(c, MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        v.setOnClickPendingIntent(R.id.w_root, PendingIntent.getActivity(c, 7002, open, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
        String today = new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(new Date());
        String title = "Railly", empty = Tr.t(c, "Ouvre Railly pour afficher les trains du jour.");
        JSONObject day = null, th = null;
        try {
            JSONObject o = new JSONObject(c.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(KEY, "{}"));
            th = o.optJSONObject("th");
            title = o.optString("title", title);
            if (o.has("none")) empty = o.optString("none", empty);
            JSONArray a = o.optJSONArray("days");
            if (a != null) for (int i = 0; i < a.length(); i++) {
                JSONObject d = a.getJSONObject(i);
                if (today.equals(d.optString("d"))) { day = d; title = title + " · " + d.optString("label"); if (d.optJSONObject("th") != null) th = d.optJSONObject("th"); break; }
            }
            if (day != null) {
                String lc = o.optString("lc", "C"), lv = o.optString("lv", "VIP");
                for (int k = 1; k <= 2; k++) {
                    String t = day.optString("t" + k, "");
                    int cId = k == 1 ? R.id.w_c1 : R.id.w_c2, vId = k == 1 ? R.id.w_v1 : R.id.w_v2;
                    v.setTextViewText(cId, lc + " : " + day.optString("c" + k, "—") + (t.isEmpty() ? "" : "   " + t));
                    v.setTextViewText(vId, lv + " : " + day.optString("v" + k, "—"));
                }
            }
        } catch (Exception ignored) {
        }
        applyTheme(v, th);
        v.setTextViewText(R.id.w_title, title);
        boolean has = day != null;
        v.setViewVisibility(R.id.w_r1, has ? View.VISIBLE : View.GONE);
        v.setViewVisibility(R.id.w_r2, has ? View.VISIBLE : View.GONE);
        v.setViewVisibility(R.id.w_empty, has ? View.GONE : View.VISIBLE);
        v.setTextViewText(R.id.w_empty, empty);
        return v;
    }

    /**
     * Couleurs du thème envoyées par la page (thème du jour : saison, thème fixé ou personnalisé).
     * Sans thème (anciennes pages), on garde les couleurs d'origine du widget.
     */
    private static void applyTheme(RemoteViews v, JSONObject th) {
        int bg = col(th, "bg", 0xFF1A1F25), a1 = col(th, "a1", 0xFFFFCC1A), on1 = col(th, "on1", 0xFF14171C);
        int ink = col(th, "ink", 0xFFFFFFFF), mut = col(th, "mut", 0xFFB9C2CC), title = col(th, "title", a1);
        v.setInt(R.id.w_bg, "setColorFilter", bg);
        v.setInt(R.id.w_bg, "setImageAlpha", 242);
        for (int id : new int[]{R.id.w_nb1, R.id.w_nb2}) v.setInt(id, "setColorFilter", a1);
        for (int id : new int[]{R.id.w_n1, R.id.w_n2}) v.setTextColor(id, on1);
        for (int id : new int[]{R.id.w_c1, R.id.w_c2}) v.setTextColor(id, ink);
        for (int id : new int[]{R.id.w_v1, R.id.w_v2, R.id.w_empty}) v.setTextColor(id, mut);
        v.setTextColor(R.id.w_title, title);
    }

    private static int col(JSONObject th, String k, int def) {
        if (th == null) return def;
        String s = th.optString(k, "");
        if (!s.matches("#[0-9a-fA-F]{6}")) return def;
        try { return Color.parseColor(s); } catch (Exception e) { return def; }
    }
}
