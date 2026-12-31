import java.util.*;

public class QualityRouterChecks {
    static int count;
    static QualityRouterDemo.Candidate row(String id, String version, String slice, int n, double bound, long cost, boolean approved) {
        return new QualityRouterDemo.Candidate(id, version, slice, n, bound, cost, approved);
    }
    static void check(boolean ok, String label) {
        if (!ok) throw new AssertionError(label);
        count++;
        System.out.println("PASS " + label);
    }
    public static void main(String[] args) {
        var small = row("small","v1","payment",200,.89,400000,true);
        var large = row("large","v2","payment",200,.97,2000000,true);
        var denied = row("unknown","v1","payment",200,.99,100000,false);
        var models = List.of(small,large,denied);
        check(QualityRouterDemo.route(models,"payment",.95,3000000).orElseThrow().equals(large),"quality floor");
        check(QualityRouterDemo.route(models,"payment",.85,3000000).orElseThrow().equals(small),"minimum eligible cost");
        check(QualityRouterDemo.route(models,"payment",.95,1000000).isEmpty(),"budget block");
        check(QualityRouterDemo.route(models,"documentation",.85,3000000).isEmpty(),"slice block");
        check(QualityRouterDemo.route(List.of(row("new","v1","payment",99,.99,1,true)),"payment",.95,10).isEmpty(),"sample block");
        check(QualityRouterDemo.route(List.of(denied),"payment",.95,1000000).isEmpty(),"approval block");
        check(QualityRouterDemo.route(List.of(row("bad","v1","payment",200,1.2,1,true)),"payment",.95,10).isEmpty(),"invalid bound above one");
        check(QualityRouterDemo.route(List.of(row("bad","v1","payment",200,Double.POSITIVE_INFINITY,1,true)),"payment",.95,10).isEmpty(),"infinite bound");
        check(QualityRouterDemo.route(List.of(row("bad","v1","payment",200,Double.NaN,1,true)),"payment",.95,10).isEmpty(),"NaN bound");
        check(QualityRouterDemo.route(List.of(row("bad","v1","payment",200,.99,-1,true)),"payment",.95,10).isEmpty(),"negative cost");
        check(QualityRouterDemo.route(List.of(row("","v1","payment",200,.99,1,true)),"payment",.95,10).isEmpty(),"blank model identity");
        check(QualityRouterDemo.route(models,"payment",-1,3000000).isEmpty(),"invalid quality threshold");
        check(QualityRouterDemo.route(models,"payment",.85,-1).isEmpty(),"invalid budget");
        var a = row("a","v1","payment",200,.99,5,true);
        var b = row("b","v1","payment",200,.99,5,true);
        check(QualityRouterDemo.route(List.of(b,a),"payment",.95,5).orElseThrow().equals(a),"stable tie break");
        check(QualityRouterDemo.route(List.of(a,row("a","v1","payment",200,.1,5,true)),"payment",.95,5).isEmpty(),"conflicting duplicate evidence blocked");
        check(QualityRouterDemo.route(List.of(a),"payment",.99,5).orElseThrow().equals(a),"inclusive thresholds");
        check(QualityRouterDemo.route(Arrays.asList(a,null),"payment",.95,5).isEmpty(),"malformed registry blocked");
        check(QualityRouterDemo.route(models,"",.85,3000000).isEmpty(),"blank slice blocked");
        check(QualityRouterDemo.route(null,"payment",.85,3000000).isEmpty(),"missing registry blocked");
        System.out.println("Checks passed: "+count);
    }
}
