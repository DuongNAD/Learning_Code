import io.jsonwebtoken.Claims;
import io.jsonwebtoken.JwtException;
import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.security.Keys;
import java.security.Key;
import java.util.Date;

public class Expire {
  public static void main(String[] args) {
    Key key = Keys.hmacShaKeyFor(
        "my_super_secret_key_at_least_32_bytes".getBytes());
    long now = System.currentTimeMillis();
    String token = Jwts.builder()
        .setSubject("123456")
        .setIssuedAt(new Date(now))
        .setExpiration(new Date(now + 3_600_000))
        .signWith(key).compact();

    Claims c = Jwts.parserBuilder().setSigningKey(key)
        .build().parseClaimsJws(token).getBody();
    long seconds = (c.getExpiration().getTime()
        - c.getIssuedAt().getTime()) / 1000;
    System.out.println("exp - iat = " + seconds);

    // Pretend the clock is 1 second past exp.
    Date later = new Date(
        c.getExpiration().getTime() + 1000);
    try {
      Jwts.parserBuilder().setSigningKey(key)
          .setClock(() -> later).build()
          .parseClaimsJws(token);
      System.out.println("still valid");
    } catch (JwtException e) {
      System.out.println(e.getClass().getSimpleName());
    }
  }
}
