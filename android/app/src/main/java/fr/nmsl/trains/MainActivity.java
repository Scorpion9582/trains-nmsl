package fr.nmsl.trains;

import android.Manifest;
import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.widget.Toast;

import java.io.File;
import java.io.FileInputStream;

import androidx.annotation.NonNull;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.webkit.WebViewAssetLoader;
import androidx.webkit.WebViewClientCompat;

public class MainActivity extends Activity {

    static final String START_URL = "https://appassets.androidplatform.net/assets/www/index.html";
    private static final int REQ_FILE = 41;
    static final int REQ_NOTIF = 42;

    private WebView webView;
    private ValueCallback<Uri[]> fileCallback;

    @SuppressLint({"SetJavaScriptEnabled", "AddJavascriptInterface"})
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        NotificationHelper.ensureChannel(this);

        WebUpdater.dropStaleCopy(this);
        webView = new WebView(this);
        webView.setBackgroundColor(0xFF1A1F25);
        setContentView(webView);
        // Android 15 affiche l'appli sous la barre d'état et la barre de navigation : on décale le contenu
        ViewCompat.setOnApplyWindowInsetsListener(webView, (v, insets) -> {
            Insets b = insets.getInsets(WindowInsetsCompat.Type.systemBars()
                    | WindowInsetsCompat.Type.displayCutout()
                    | WindowInsetsCompat.Type.ime());
            v.setPadding(b.left, b.top, b.right, b.bottom);
            return WindowInsetsCompat.CONSUMED;
        });

        final WebViewAssetLoader loader = new WebViewAssetLoader.Builder()
                .addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this))
                .build();

        WebSettings s = webView.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setMediaPlaybackRequiresUserGesture(true);

        webView.setWebViewClient(new WebViewClientCompat() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                Uri u = request.getUrl();
                // Page mise à jour depuis GitHub : servie à la même adresse, donc les données sont conservées
                if ("appassets.androidplatform.net".equals(u.getHost()) && "/assets/www/index.html".equals(u.getPath())) {
                    File f = WebUpdater.updatedPage(MainActivity.this);
                    if (f != null) {
                        try {
                            WebResourceResponse r = new WebResourceResponse("text/html", "utf-8", new FileInputStream(f));
                            java.util.Map<String, String> h = new java.util.HashMap<>();
                            h.put("Cache-Control", "no-store");
                            r.setResponseHeaders(h);
                            return r;
                        } catch (Exception ignored) { }
                    }
                }
                return loader.shouldInterceptRequest(u);
            }

            @Override
            public boolean shouldOverrideUrlLoading(@NonNull WebView view, @NonNull WebResourceRequest request) {
                Uri uri = request.getUrl();
                if ("appassets.androidplatform.net".equals(uri.getHost())) return false;
                // Liens externes : ouverts dans le navigateur du téléphone
                try {
                    startActivity(new Intent(Intent.ACTION_VIEW, uri));
                } catch (Exception ignored) { }
                return true;
            }
        });

        webView.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback, FileChooserParams params) {
                if (fileCallback != null) fileCallback.onReceiveValue(null);
                fileCallback = callback;
                Intent intent = new Intent(Intent.ACTION_GET_CONTENT);
                intent.addCategory(Intent.CATEGORY_OPENABLE);
                boolean images = false;
                for (String t : params.getAcceptTypes()) if (t != null && t.contains("image/")) images = true;
                if (images) {
                    intent.setType("image/*");
                } else {
                    intent.setType("*/*");
                    intent.putExtra(Intent.EXTRA_MIME_TYPES, new String[]{
                            "text/csv", "text/comma-separated-values", "text/plain",
                            "application/json", "application/octet-stream"});
                }
                if (params.getMode() == FileChooserParams.MODE_OPEN_MULTIPLE)
                    intent.putExtra(Intent.EXTRA_ALLOW_MULTIPLE, true);
                try {
                    startActivityForResult(Intent.createChooser(intent, Tr.t(MainActivity.this, "Choisir un fichier")), REQ_FILE);
                } catch (Exception e) {
                    fileCallback = null;
                    return false;
                }
                return true;
            }
        });

        webView.addJavascriptInterface(new AndroidBridge(this), "AndroidBridge");

        if (savedInstanceState != null) webView.restoreState(savedInstanceState);
        else webView.loadUrl(START_URL);

        final long started = System.currentTimeMillis();
        WebUpdater.check(this, () -> {
            if (webView == null) return;
            if (System.currentTimeMillis() - started < 20000) {
                webView.reload();
                Toast.makeText(this, Tr.t(this, "Appli mise à jour"), Toast.LENGTH_SHORT).show();
            } else {
                Toast.makeText(this, Tr.t(this, "Mise à jour prête : elle s'appliquera au prochain lancement"), Toast.LENGTH_LONG).show();
            }
        });
    }

    /** Appelé par le pont JavaScript après un changement de canal : télécharge la version du canal et recharge. */
    void refreshFromChannel() {
        WebUpdater.check(this, () -> {
            if (webView == null) return;
            webView.reload();
            Toast.makeText(this, Tr.t(this, "beta".equals(WebUpdater.channel(this)) ? "Version bêta chargée" : "Version stable chargée"), Toast.LENGTH_SHORT).show();
        });
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode == REQ_FILE && fileCallback != null) {
            Uri[] result = null;
            if (resultCode == RESULT_OK && data != null) {
                if (data.getClipData() != null && data.getClipData().getItemCount() > 0) {
                    int n = Math.min(12, data.getClipData().getItemCount());
                    result = new Uri[n];
                    for (int i = 0; i < n; i++) result[i] = data.getClipData().getItemAt(i).getUri();
                } else if (data.getData() != null) {
                    result = new Uri[]{data.getData()};
                }
            }
            fileCallback.onReceiveValue(result);
            fileCallback = null;
        }
    }

    void askNotificationPermission() {
        if (Build.VERSION.SDK_INT >= 33
                && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(new String[]{Manifest.permission.POST_NOTIFICATIONS}, REQ_NOTIF);
        }
    }

    @Override
    public void onRequestPermissionsResult(int requestCode, @NonNull String[] permissions, @NonNull int[] grantResults) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults);
        if (requestCode == REQ_NOTIF && webView != null) {
            // Prévient la page que l'état des notifications a changé
            webView.evaluateJavascript(
                    "window.dispatchEvent(new Event('androidnotif'))", null);
        }
    }

    @Override
    protected void onSaveInstanceState(@NonNull Bundle outState) {
        super.onSaveInstanceState(outState);
        if (webView != null) webView.saveState(outState);
    }

    @SuppressWarnings("deprecation")
    @Override
    public void onBackPressed() {
        if (webView != null && webView.canGoBack()) webView.goBack();
        else super.onBackPressed();
    }

    @Override
    protected void onDestroy() {
        if (webView != null) {
            webView.removeJavascriptInterface("AndroidBridge");
            webView.destroy();
            webView = null;
        }
        super.onDestroy();
    }
}
