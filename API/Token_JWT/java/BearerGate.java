import io.jsonwebtoken.JwtException;
import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.security.Keys;
import java.security.Key;

public class BearerGate {
  static final Key KEY = Keys.hmacShaKeyFor(
      "my_super_secret_key_at_least_32_bytes".getBytes());

  // What a JWT filter does for every request.
  static int check(String authHeader) {
    if (authHeader == null
        || !authHeader.startsWith("Bearer ")) {
      return 401; // no token
    }
    String token = authHeader.substring(7);
    try {
      Jwts.parserBuilder().setSigningKey(KEY).build()
          .parseClaimsJws(token);
      return 200; // claims become the current user
    } catch (JwtException e) {
      return 401; // bad signature, expired, malformed
    }
  }

  public static void main(String[] args) {
    String good = Jwts.builder().setSubject("123456")
        .signWith(KEY).compact();
    System.out.println(check(null));
    System.out.println(check("Token abc123"));
    System.out.println(check("Bearer abc.def.ghi"));
    System.out.println(check("Bearer " + good));
  }
}
