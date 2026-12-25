import java.util.*;
public class QualityRouterDemo {
 record Candidate(String id, String version, String slice, int n, double lowerBound, long costMicros, boolean approved) {}
 static Optional<Candidate> route(List<Candidate> models, String slice, double floor, long budget) {
  return models.stream().filter(m -> m.approved() && m.slice().equals(slice) && m.n() >= 100 && m.lowerBound() >= floor && m.costMicros() <= budget).min(Comparator.comparingLong(Candidate::costMicros));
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
