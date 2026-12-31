import java.util.*;
public class QualityRouterDemo {
 record Candidate(String id, String version, String slice, int n, double lowerBound, long costMicros, boolean approved) {}
 // Synthetic supplied lower bounds and costs: not live measurements or model calls.
 record Identity(String id, String version, String slice) {}
 static boolean probability(double value) {
  return Double.isFinite(value) && value >= 0 && value <= 1;
 }
 static boolean named(String value) {
  return value != null && !value.isBlank();
 }
 static Optional<Candidate> route(List<Candidate> models, String slice, double floor, long budget) {
  if (models == null || !named(slice) || !probability(floor) || budget < 0) return Optional.empty();
  Set<Identity> seen = new HashSet<>();
  for (Candidate m : models) {
   if (m == null || !named(m.id()) || !named(m.version()) || !named(m.slice())
       || m.n() < 0 || !probability(m.lowerBound()) || m.costMicros() < 0
       || !seen.add(new Identity(m.id(), m.version(), m.slice()))) return Optional.empty();
  }
  return models.stream()
      .filter(m -> m.approved() && m.slice().equals(slice) && m.n() >= 100
          && m.lowerBound() >= floor && m.costMicros() <= budget)
      .min(Comparator.comparingLong(Candidate::costMicros)
          .thenComparing(Candidate::id).thenComparing(Candidate::version));
 }
 static void check(boolean ok) { if (!ok) throw new AssertionError(); }
 public static void main(String[] args) {
  var cheap = new Candidate("small","v1","payment",200,.89,400000,true);
  var strong = new Candidate("large","v2","payment",200,.97,2000000,true);
  var unapproved = new Candidate("unknown","v1","payment",200,.99,100000,false);
  var models = List.of(cheap,strong,unapproved);
  check(route(models,"payment",.95,3000000).orElseThrow().equals(strong));
  check(route(models,"payment",.85,3000000).orElseThrow().equals(cheap));
  check(route(models,"payment",.95,1000000).isEmpty());
  check(route(models,"documentation",.85,3000000).isEmpty());
  check(route(List.of(new Candidate("small","v2","payment",10,.99,100000,true)),"payment",.95,3000000).isEmpty());
  System.out.println("PASS: 5 routing policy scenarios");
 }
}
