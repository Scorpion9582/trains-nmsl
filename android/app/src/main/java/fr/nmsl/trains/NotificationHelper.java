package fr.nmsl.trains;

import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.content.Context;
import android.os.Build;

import androidx.core.app.NotificationManagerCompat;

final class NotificationHelper {

    static final String CHANNEL_ID = "trains";

    private NotificationHelper() { }

    static void ensureChannel(Context ctx) {
        if (Build.VERSION.SDK_INT >= 26) {
            NotificationManager nm = ctx.getSystemService(NotificationManager.class);
            if (nm != null && nm.getNotificationChannel(CHANNEL_ID) == null) {
                NotificationChannel ch = new NotificationChannel(CHANNEL_ID,
                        ctx.getString(R.string.channel_name), NotificationManager.IMPORTANCE_HIGH);
                ch.setDescription(ctx.getString(R.string.channel_desc));
                nm.createNotificationChannel(ch);
            }
        }
    }

    static boolean enabled(Context ctx) {
        return NotificationManagerCompat.from(ctx).areNotificationsEnabled();
    }
}
