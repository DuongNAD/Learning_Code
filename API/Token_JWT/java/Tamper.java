import io.jsonwebtoken.JwtException;
import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.security.Keys;
import java.security.Key;
import java.util.Base64;

public class Tamper {
  public static void main(String[] args) {
    Key key = Keys.hmacShaKeyFor(
        "my_super_secret_key_at_least_32_bytes".getBytes());
    String token = Jwts.builder()
        .setSubject("123456").claim("role", "user")
        .signWith(key).compact();

    // An attacker edits the payload.
    String[] p = token.split("\\.");
    String body = new String(
        Base64.getUrlDecoder().decode(p[1]))
        .replace("\"user\"", "\"admin\"");
    String p1 = Base64.getUrlEncoder()
        .withoutPadding().encodeToString(body.getBytes());
    String forged = p[0] + "." + p1 + "." + p[2];

    System.out.println(body);
    try {
      Jwts.parserBuilder().setSigningKey(key).build()
          .parseClaimsJws(forged);
      System.out.println("accepted");
    } catch (JwtException e) {
      System.out.println(e.getClass().getSimpleName());
    }
  }
}
