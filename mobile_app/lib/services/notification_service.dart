import 'package:flutter_tts/flutter_tts.dart';

class NotificationService {

  static final FlutterTts _tts = FlutterTts();

  static bool isInitialized = false;

  static Future init() async {
    if (isInitialized) return;

    await _tts.setLanguage("en-US");
    await _tts.setSpeechRate(0.5);
    await _tts.setVolume(1.0);
    await _tts.setPitch(1.0);

    isInitialized = true;
  }

  static Future speak(String message) async {
    await init();

    await _tts.stop(); // stop previous speech
    await _tts.speak(message);
  }
}