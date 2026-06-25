import 'dart:convert';
import 'package:http/http.dart' as http;

class ApiService {

  // Emulator → 10.0.2.2
  static const String baseUrl = "http://10.0.2.2:8000";

  // ================= REGISTER =================
  static Future<Map<String, dynamic>> register(
      Map<String, dynamic> data) async {

    final response = await http.post(
      Uri.parse("$baseUrl/register"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode(data),
    );

    print("REGISTER STATUS: ${response.statusCode}");
    print("REGISTER BODY: ${response.body}");

    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception("Registration failed");
    }
  }

  // ================= LOGIN =================
  static Future<Map<String, dynamic>> login(
      Map<String, dynamic> data) async {

    final response = await http.post(
      Uri.parse("$baseUrl/login"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode(data),
    );

    print("LOGIN STATUS: ${response.statusCode}");
    print("LOGIN BODY: ${response.body}");

    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception("Login failed");
    }
  }

  // ================= GET ALERTS =================
  static Future<List<dynamic>> getAlerts() async {

    final response = await http.get(
      Uri.parse("$baseUrl/alerts"),
    );

    print("ALERT STATUS: ${response.statusCode}");
    print("ALERT BODY: ${response.body}");

    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      return [];
    }
  }
}