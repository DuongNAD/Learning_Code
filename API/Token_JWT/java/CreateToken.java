import io.jsonwebtoken.Claims;
import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.security.Keys;
import java.nio.charset.StandardCharsets;
import java.security.Key;
import java.util.Date;

public class CreateToken {
  static final String SECRET =
      "my_super_secret_key_at_least_32_bytes";

  public static void main(String[] args) {
    Key key = Keys.hmacShaKeyFor(
        SECRET.getBytes(StandardCharsets.UTF_8));
    long now = System.currentTimeMillis();

    String token = Jwts.builder()
        .setSubject("123456")
        .claim("email", "user@example.com")
        .claim("role", "admin")
        .setIssuedAt(new Date(now))
        .setExpiration(new Date(now + 3_600_000))
        .signWith(key)
        .compact();
    System.out.println("Token: " + token);

    Claims claims = Jwts.parserBuilder()
        .setSigningKey(key).build()
        .parseClaimsJws(token).getBody();
    System.out.println("Claims: " + claims);
  }
}
