package com.example

import android.Manifest
import android.content.ContentValues
import android.content.Intent
import android.content.pm.PackageManager
import android.media.MediaScannerConnection
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.Environment
import android.provider.MediaStore
import android.util.Base64
import android.util.Log
import android.view.ViewGroup
import android.webkit.JavascriptInterface
import android.webkit.PermissionRequest
import android.webkit.ValueCallback
import android.webkit.WebChromeClient
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.Toast
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.ActivityResultLauncher
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.safeDrawingPadding
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.viewinterop.AndroidView
import androidx.core.content.ContextCompat
import com.example.ui.theme.MyApplicationTheme
import java.io.File
import java.io.FileOutputStream
import java.io.IOException

class MainActivity : ComponentActivity() {

  private var fileUploadCallback: ValueCallback<Array<Uri>>? = null
  private var pendingPermissionRequest: PermissionRequest? = null

  private val filePickerLauncher: ActivityResultLauncher<Intent> =
    registerForActivityResult(ActivityResultContracts.StartActivityForResult()) { result ->
      if (result.resultCode == RESULT_OK) {
        val uri = result.data?.data
        if (uri != null) {
          fileUploadCallback?.onReceiveValue(arrayOf(uri))
        } else {
          val clipData = result.data?.clipData
          if (clipData != null && clipData.itemCount > 0) {
            val uris = Array(clipData.itemCount) { i -> clipData.getItemAt(i).uri }
            fileUploadCallback?.onReceiveValue(uris)
          } else {
            fileUploadCallback?.onReceiveValue(null)
          }
        }
      } else {
        fileUploadCallback?.onReceiveValue(null)
      }
      fileUploadCallback = null
    }

  private val audioPermissionLauncher: ActivityResultLauncher<String> =
    registerForActivityResult(ActivityResultContracts.RequestPermission()) { isGranted ->
      if (isGranted) {
        pendingPermissionRequest?.grant(pendingPermissionRequest?.resources)
      } else {
        pendingPermissionRequest?.deny()
      }
      pendingPermissionRequest = null
    }

  override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    enableEdgeToEdge()

    setContent {
      MyApplicationTheme {
        Surface(
          modifier = Modifier.fillMaxSize(),
          color = Color(0xFF0F121A)
        ) {
          PedalWebViewScreen(
            activity = this@MainActivity,
            onOpenFilePicker = { callback, intent ->
              fileUploadCallback?.onReceiveValue(null)
              fileUploadCallback = callback
              filePickerLauncher.launch(intent)
              true
            },
            onRequestAudioPermission = { request ->
              if (ContextCompat.checkSelfPermission(
                  this,
                  Manifest.permission.RECORD_AUDIO
                ) == PackageManager.PERMISSION_GRANTED
              ) {
                request.grant(request.resources)
              } else {
                pendingPermissionRequest = request
                audioPermissionLauncher.launch(Manifest.permission.RECORD_AUDIO)
              }
            }
          )
        }
      }
    }
  }
}

class AndroidBridge(private val activity: ComponentActivity) {

  @JavascriptInterface
  fun saveFile(base64Data: String, fileName: String, mimeType: String): String {
    return try {
      val cleanBase64 = if (base64Data.contains(",")) {
        base64Data.substringAfter(",")
      } else {
        base64Data
      }
      val bytes = Base64.decode(cleanBase64, Base64.DEFAULT)

      val finalMime = if (mimeType.isNotBlank()) {
        mimeType
      } else {
        when {
          fileName.endsWith(".mp3", ignoreCase = true) -> "audio/mpeg"
          fileName.endsWith(".mp4", ignoreCase = true) -> "video/mp4"
          fileName.endsWith(".webm", ignoreCase = true) -> "video/webm"
          else -> "audio/wav"
        }
      }

      var savedPath = "Downloads/$fileName"

      if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
        val contentValues = ContentValues().apply {
          put(MediaStore.MediaColumns.DISPLAY_NAME, fileName)
          put(MediaStore.MediaColumns.MIME_TYPE, finalMime)
          put(MediaStore.MediaColumns.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS)
          put(MediaStore.MediaColumns.IS_PENDING, 1)
        }

        val resolver = activity.contentResolver
        val uri = resolver.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, contentValues)
          ?: throw IOException("Failed to create MediaStore entry in Downloads")

        resolver.openOutputStream(uri)?.use { stream ->
          stream.write(bytes)
          stream.flush()
        } ?: throw IOException("Failed to open output stream")

        contentValues.clear()
        contentValues.put(MediaStore.MediaColumns.IS_PENDING, 0)
        resolver.update(uri, contentValues, null, null)
      } else {
        val downloadsDir = Environment.getExternalStoragePublicDirectory(Environment.DIRECTORY_DOWNLOADS)
        if (!downloadsDir.exists()) {
          downloadsDir.mkdirs()
        }
        val file = File(downloadsDir, fileName)
        FileOutputStream(file).use { stream ->
          stream.write(bytes)
          stream.flush()
        }
        savedPath = file.absolutePath
        MediaScannerConnection.scanFile(activity, arrayOf(file.absolutePath), arrayOf(finalMime), null)
      }

      activity.runOnUiThread {
        Toast.makeText(activity, "फ़ाइल Downloads फ़ोल्डर में सेव हो गई:\n$fileName", Toast.LENGTH_LONG).show()
      }
      "SUCCESS:$savedPath"
    } catch (e: Exception) {
      Log.e("AndroidBridge", "Error saving file: ${e.message}", e)
      activity.runOnUiThread {
        Toast.makeText(activity, "सेव करने में समस्या: ${e.localizedMessage}", Toast.LENGTH_SHORT).show()
      }
      "ERROR:${e.message}"
    }
  }

  @JavascriptInterface
  fun saveAudio(base64Data: String, fileName: String): String {
    return saveFile(base64Data, fileName, "audio/wav")
  }
}

@Composable
fun PedalWebViewScreen(
  activity: ComponentActivity,
  onOpenFilePicker: (ValueCallback<Array<Uri>>, Intent) -> Boolean,
  onRequestAudioPermission: (PermissionRequest) -> Unit
) {
  var webViewRef: WebView? = remember { null }

  BackHandler(enabled = true) {
    val wv = webViewRef
    if (wv != null) {
      wv.evaluateJavascript("(function(){ return window.handleBackPress ? window.handleBackPress() : false; })()") { result ->
        if (result == "false") {
          if (wv.canGoBack()) {
            wv.goBack()
          } else {
            activity.finish()
          }
        }
      }
    } else {
      activity.finish()
    }
  }

  Box(
    modifier = Modifier
      .fillMaxSize()
      .background(Color(0xFF0F121A))
      .safeDrawingPadding()
  ) {
    AndroidView(
      modifier = Modifier.fillMaxSize(),
      factory = { context ->
        WebView(context).apply {
          layoutParams = ViewGroup.LayoutParams(
            ViewGroup.LayoutParams.MATCH_PARENT,
            ViewGroup.LayoutParams.MATCH_PARENT
          )
          setBackgroundColor(android.graphics.Color.parseColor("#0F121A"))

          settings.apply {
            javaScriptEnabled = true
            domStorageEnabled = true
            mediaPlaybackRequiresUserGesture = false
            allowFileAccess = true
            allowContentAccess = true
            cacheMode = WebSettings.LOAD_DEFAULT
            useWideViewPort = true
            loadWithOverviewMode = true
            displayZoomControls = false
            builtInZoomControls = false
            mixedContentMode = WebSettings.MIXED_CONTENT_ALWAYS_ALLOW
          }

          addJavascriptInterface(AndroidBridge(activity), "AndroidBridge")

          setDownloadListener { url, _, _, _, _ ->
            try {
              val intent = Intent(Intent.ACTION_VIEW, Uri.parse(url))
              context.startActivity(intent)
            } catch (e: Exception) {
              Log.e("WebView", "DownloadListener error", e)
            }
          }

          webViewClient = object : WebViewClient() {
            override fun shouldOverrideUrlLoading(view: WebView?, url: String?): Boolean {
              return false
            }
          }

          webChromeClient = object : WebChromeClient() {
            override fun onShowFileChooser(
              view: WebView?,
              filePathCallback: ValueCallback<Array<Uri>>?,
              fileChooserParams: FileChooserParams?
            ): Boolean {
              if (filePathCallback == null) return false
              val intent = fileChooserParams?.createIntent() ?: Intent(Intent.ACTION_GET_CONTENT).apply {
                type = "*/*"
                putExtra(Intent.EXTRA_MIME_TYPES, arrayOf("audio/*", "video/*"))
              }
              return onOpenFilePicker(filePathCallback, intent)
            }

            override fun onPermissionRequest(request: PermissionRequest?) {
              if (request == null) return
              val resources = request.resources
              if (resources.contains(PermissionRequest.RESOURCE_AUDIO_CAPTURE)) {
                onRequestAudioPermission(request)
              } else {
                request.grant(resources)
              }
            }
          }

          loadUrl("file:///android_asset/DD_Series_Delay_APP.html")
          webViewRef = this
        }
      },
      update = {
        webViewRef = it
      }
    )
  }
}
