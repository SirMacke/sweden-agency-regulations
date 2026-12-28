import AgencyLaw.Test
import AgencyLaw.Municipal.Check

namespace AgencyLaw.Municipal.Test
open AgencyLaw.Test

def missing : Claim :=
  ⟨mk "3 kap. 3 a–c §§ (2000:1)" "2000:1" (.noArt cat 0 "sfs-2000-1" "3:3b"), "3 kap. 3 a–c §§"⟩

example : missing.ok = true := by decide +kernel
example : (Claim.mk missing.finding "3 kap. 3 b §").ok = false := by decide +kernel
example : designates "3 kap. 3 a–c §§" "3:3d" = false := by decide +kernel
example : designates "3 Kap. 4 a §" "3:4a" = true := by decide +kernel
example : designates "3 kap. 4 a §" "2:4a" = false := by decide +kernel
example : (Claim.mk (mk "1990: 1" "1990: 1" (.actInactive cat 1 "sfs-1990-1")) "").ok = true := by decide +kernel
example : (Claim.mk (mk "1990:2" "1990:2" (.actInactive cat 1 "sfs-1990-1")) "").ok = false := by decide +kernel
example : actKey "1971.511" = "sfs-1971-511".toList := by decide +kernel

def title : FutureClaim :=
  ⟨"test", site, "4 kap. 8 § avfallsförordningen", "avfallsförordningen", "4 kap. 8 §", ""⟩

example : title.ok = true := by decide +kernel
example : ({ title with marker := "4 kap. 9 §" } : FutureClaim).ok = false := by decide +kernel
example : ({ title with cites := "2020:614" } : FutureClaim).ok = false := by decide +kernel

def future : FutureWording :=
  ⟨⟨[⟨"sfs-2020-614", .inForce, 2020, [⟨"4:8", .inForce, []⟩]⟩],
    0, "sfs-2020-614", some 0, "4:8", "", none⟩,
    "2020/614/kap-4/8.md", "8 § /Träder i kraft I:2028-01-01/", 20261028, 20280101⟩

example : future.ok = true := by decide +kernel
example : ({ future with snapshot := 20280101 } : FutureWording).ok = false := by decide +kernel
example : ({ future with heading := "8 § /Träder i kraft I:2027-01-01/" } : FutureWording).ok = false := by decide +kernel
example : ({ future with loc := { future.loc with art := "4:9" } } : FutureWording).ok = false := by decide +kernel

def paired : ContextClaim :=
  ⟨⟨mk "avfallsförordningen (2011:927)" "2011:927"
      (.actInactive [⟨"sfs-2011-927", .repealed, 2011, []⟩] 0 "sfs-2011-927"), ""⟩,
    "enligt 24 § Avfallsförordningen", "24 § Avfallsförordningen"⟩

example : paired.ok = true := by decide +kernel
example : ({ paired with marker := "12 § Avfallsförordningen" } : ContextClaim).ok = false := by decide +kernel
example : ({ paired with anchor := missing } : ContextClaim).ok = false := by decide +kernel

end AgencyLaw.Municipal.Test
