import io.jsonwebtoken.JwtException;
import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.security.Keys;
import java.security.Key;

// The same check() as BearerGate.java, with a print on every
// branch. "line N" refers to the line numbers in BearerGate.java.
public class BearerGateTrace {
  static final Key KEY = Keys.hmacShaKeyFor(
      "my_super_secret_key_at_least_32_bytes".getBytes());

  static int check(String authHeader) {
    System.out.println("check(" + show(authHeader) + ")");
    if (authHeader == null
        || !authHeader.startsWith("Bearer ")) {
      System.out.println(authHeader == null
          ? "  line 12: authHeader == null is true"
          : "  line 13: startsWith(\"Bearer \") is false");
      System.out.println("  line 14: return 401");
      return 401;
    }
    String token = authHeader.substring(7);
    System.out.println("  line 16: token = " + show(token));
    try {
      Jwts.parserBuilder().setSigningKey(KEY).build()
          .parseClaimsJws(token);
      System.out.println("  line 19: parseClaimsJws OK");
      System.out.println("  line 20: return 200");
      return 200;
    } catch (JwtException e) {
      System.out.println("  line 19: throws "
          + e.getClass().getSimpleName());
      System.out.println("  line 22: catch, return 401");
      return 401;
    }
  }

  // Quote a string and shorten long tokens so each line fits.
  static String show(String s) {
    if (s == null) {
      return "null";
    }
    String t = s.length() > 24 ? s.substring(0, 24) + "..." : s;
    return "\"" + t + "\"";
  }

  public static void main(String[] args) {
    String good = Jwts.builder().setSubject("123456")
        .signWith(KEY).compact();
    String[] headers = {
      null, "Token abc123", "Bearer abc.def.ghi", "Bearer " + good
    };
    for (String h : headers) {
      System.out.println("  => " + check(h));
      System.out.println();
    }
  }
}
