import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.security.Keys;
import java.util.Base64;
import java.util.Date;

public class Decode {
  public static void main(String[] args) {
    byte[] secret =
        "my_super_secret_key_at_least_32_bytes".getBytes();
    String token = Jwts.builder()
        .setSubject("123456")
        .claim("role", "user")
        .setIssuedAt(new Date())
        .setExpiration(new Date(
            System.currentTimeMillis() + 3_600_000))
        .signWith(Keys.hmacShaKeyFor(secret))
        .compact();

    // No secret from here on: Base64URL only.
    String[] parts = token.split("\\.");
    Base64.Decoder dec = Base64.getUrlDecoder();
    System.out.println(
        new String(dec.decode(parts[0])));
    System.out.println(
        new String(dec.decode(parts[1])));
  }
}
