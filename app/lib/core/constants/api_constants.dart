class ApiConstants {
  // Current Wi-Fi IP of laptop: 192.168.109.87
  // Or 127.0.0.1 when using USB with 'adb reverse tcp:8000 tcp:8000'
  static const String defaultEmulatorUrl = "http://10.0.2.2:8000";
  static const String defaultLocalUrl = "http://127.0.0.1:8000";
  static const String defaultWifiUrl = "http://192.168.109.87:8000";

  // Current active backend base URL
  static String baseUrl = defaultWifiUrl;

  static const String linkEndpoint = "/v1/analyze/link";
  static const String textEndpoint = "/v1/analyze/text";
  static const String qrEndpoint = "/v1/analyze/qr";
  static const String deepScanEndpoint = "/v1/deepscan";
  static const String blocklistCheckEndpoint = "/v1/blocklist/check";
  static const String guardCheckEndpoint = "/v1/guard/check";
  static const String reportEndpoint = "/v1/report";
  static const String metricsEndpoint = "/v1/metrics";
  static const String healthEndpoint = "/health";
  static const String copilotEndpoint = "/v1/copilot/chat";
}
