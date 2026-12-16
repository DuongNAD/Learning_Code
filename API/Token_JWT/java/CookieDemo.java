import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.CookieManager;
import java.net.InetSocketAddress;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

// A server that remembers you with a session cookie, and a client
// whose CookieManager plays the browser's cookie jar.
// Run with "nojar" to see the same calls without a cookie jar.
public class CookieDemo {
  // Session store on the server: session id -> user.
  static final Map<String, String> SESSIONS =
      new ConcurrentHashMap<>();

  static void login(HttpExchange ex) throws IOException {
    String sid = UUID.randomUUID().toString();
    SESSIONS.put(sid, "alice");
    ex.getResponseHeaders().add("Set-Cookie",
        "sid=" + sid + "; HttpOnly; SameSite=Lax");
    send(ex, 200, "logged in");
  }

  static void me(HttpExchange ex) throws IOException {
    var h = ex.getRequestHeaders();
    String c = h.getFirst("Cookie");
    if (c == null || !c.startsWith("sid=")) {
      send(ex, 401, "no session cookie");
      return;
    }
    String user = SESSIONS.get(c.substring(4));
    if (user == null) {
      send(ex, 401, "unknown session");
      return;
    }
    send(ex, 200, "hello " + user);
  }

  static void send(HttpExchange ex, int code, String body)
      throws IOException {
    byte[] b = body.getBytes(StandardCharsets.UTF_8);
    ex.sendResponseHeaders(code, b.length);
    ex.getResponseBody().write(b);
    ex.close();
  }

  public static void main(String[] args) throws Exception {
    HttpServer server = HttpServer.create(
        new InetSocketAddress("localhost", 0), 0);
    server.createContext("/login", CookieDemo::login);
    server.createContext("/me", CookieDemo::me);
    server.start();
    String base = "http://localhost:" + server.getAddress().getPort();

    boolean jar = !(args.length > 0 && args[0].equals("nojar"));
    HttpClient.Builder b = HttpClient.newBuilder();
    if (jar) {
      b.cookieHandler(new CookieManager());
    }
    HttpClient client = b.build();

    call(client, "GET", base + "/me");
    HttpResponse<String> r = call(client, "POST", base + "/login");
    System.out.println("  Set-Cookie: "
        + r.headers().firstValue("Set-Cookie").orElse("-"));
    call(client, "GET", base + "/me");
    server.stop(0);
  }

  static HttpResponse<String> call(HttpClient c, String method,
      String url) throws Exception {
    HttpRequest req = HttpRequest.newBuilder(URI.create(url))
        .method(method, HttpRequest.BodyPublishers.noBody()).build();
    HttpResponse<String> r =
        c.send(req, HttpResponse.BodyHandlers.ofString());
    System.out.println(method + " " + URI.create(url).getPath()
        + " -> " + r.statusCode() + " " + r.body());
    return r;
  }
}
