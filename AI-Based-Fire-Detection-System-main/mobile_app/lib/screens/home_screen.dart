import 'dart:async';
import 'package:flutter/material.dart';
import '../services/api_service.dart';
import '../services/notification_service.dart';

class HomeScreen extends StatefulWidget {
  @override
  _HomeScreenState createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {

  Timer? alertTimer;
  String? lastAlertId;

  @override
  void initState() {
    super.initState();

    alertTimer = Timer.periodic(Duration(seconds: 5), (timer) {
      checkForNewAlerts();
    });
  }

  @override
  void dispose() {
    alertTimer?.cancel();
    super.dispose();
  }

  void checkForNewAlerts() async {
    try {
      final alerts = await ApiService.getAlerts();

      if (alerts.isNotEmpty) {
        final latest = alerts[0];

        // 🔥 Only trigger if NEW alert
        if (latest["_id"] != lastAlertId) {
          lastAlertId = latest["_id"];

          // 🔊 Voice
          NotificationService.speak(
              "Warning fire detected nearby please be careful");

          // 🚨 Popup
          if (!mounted) return;

          showDialog(
            context: context,
            builder: (_) => AlertDialog(
              title: Text("🚨 Fire Alert"),
              content: Text("Fire detected nearby! Stay safe."),
              actions: [
                TextButton(
                  onPressed: () => Navigator.pop(context),
                  child: Text("OK"),
                )
              ],
            ),
          );
        }
      }

    } catch (e) {
      print("Error fetching alerts: $e");
    }
  }

  void testVoice() {
    NotificationService.speak(
        "Warning accident detected nearby please be careful");
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text("Home")),
      body: Center(
        child: ElevatedButton(
          onPressed: testVoice,
          child: Text("Test Voice Alert"),
        ),
      ),
    );
  }
}